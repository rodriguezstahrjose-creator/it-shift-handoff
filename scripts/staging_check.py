"""Deploy to a disposable loopback WSGI server and verify the handoff over HTTP.

No credentials are printed or written to evidence. The temp database and server
are removed after the check. Not a service for operational use.
"""
import json
import tempfile
import threading
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPCookieProcessor, Request, build_opener
from wsgiref.simple_server import WSGIRequestHandler, make_server

from handoff import create_app
from handoff.__main__ import seed_demo
from handoff.db import initialize


class QuietRequests(WSGIRequestHandler):
    def log_message(self, *args):
        pass


def main():
    with tempfile.TemporaryDirectory(prefix='handoff-stage-') as folder:
        app = create_app({'DATABASE': str(Path(folder) / 'demo.sqlite')})
        with app.app_context():
            initialize()
            password = seed_demo()
        with make_server('127.0.0.1', 0, app, handler_class=QuietRequests) as server:
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            url = f'http://127.0.0.1:{server.server_port}'
            client = build_opener(HTTPCookieProcessor(CookieJar()))

            def request(method, path, expected, data=None, csrf=None):
                headers = {'Content-Type': 'application/json'} if data is not None else {}
                if csrf:
                    headers['X-CSRF-Token'] = csrf
                req = Request(url + path, method=method, headers=headers,
                              data=None if data is None else json.dumps(data).encode())
                try:
                    res = client.open(req, timeout=10)
                except HTTPError as exc:
                    res = exc
                with res:
                    if res.status != expected:
                        raise RuntimeError(f'{method} {path}: expected {expected}; got {res.status}')
                    raw = res.read()
                    result = json.loads(raw) if res.headers.get_content_type() == 'application/json' else raw
                    print(f'{method:4} {path} -> {res.status}')
                    return result

            try:
                print('Started isolated staging on 127.0.0.1; seeded fictional database.')
                assert b'Handoff review' in request('GET', '/', 200)
                assert request('GET', '/api/v1/shifts', 401)['error']['code'] == 'UNAUTHENTICATED'
                guest = request('GET', '/api/v1/session', 200)
                auth = request('POST', '/api/v1/session', 200,
                               {'username': 'technician', 'password': password}, guest['csrf_token'])
                assert auth['authenticated']
                csrf = auth['csrf_token']
                shift = request('GET', '/api/v1/shifts', 200)['items'][0]['id']
                sh = '/api/v1/shifts/' + shift
                notes = {n['id']: n['text'] for n in request('GET', sh + '/notes', 200)['items']}
                draft = request('POST', sh + '/summaries', 201,
                                {'mode': 'textrank', 'max_sentences': 5}, csrf)
                assert len(draft['items']) == 5
                for item in draft['source_sentences']:
                    assert notes[item['note_id']][item['start']:item['end']] == item['text']
                categories = ('unresolved', 'completed', 'pending')
                items = [dict(item, category=categories[i % 3]) for i, item in enumerate(draft['items'])]
                summary = '/api/v1/summaries/' + draft['id']
                review = request('PUT', summary + '/review', 200,
                                 {'expected_version': draft['version'], 'items': items}, csrf)
                request('POST', summary + '/approval', 201,
                        {'expected_version': review['version'], 'source_review_confirmed': True,
                         'completeness_confirmed': True}, csrf)
                approved = request('GET', summary, 200)
                assert approved['status'] == 'approved'
                assert approved['approval']['source_revision'] == approved['source_revision']
                request('PUT', summary + '/review', 409,
                        {'expected_version': approved['version'], 'items': items}, csrf)
                print('PASS: authenticated TextRank, source fidelity, review, approval, reopen, immutability.')
            finally:
                server.shutdown()
                worker.join(timeout=5)
        print('Tore down the staging server and disposable database.')


if __name__ == '__main__':
    main()
