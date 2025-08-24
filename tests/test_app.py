from http import HTTPStatus


def test_root_deve_retornar_ola_mundo(client):
    """setup act assert teardown"""
    response = client.get('/')
    assert response.json() == {'message': 'Olá mundo!'}
    assert response.status_code == HTTPStatus.OK


def test_batatinha_deve_retornar_ola_mundo_em_html(client):
    response = client.get('/batatinha')
    assert response.text == """<p>olá mundo</p>"""
    assert response.status_code == HTTPStatus.OK


def test_create_user(client):
    response = client.post(
        '/users/',
        json={
            'username': 'alice',
            'email': 'alice@example.com',
            'password': 'secret',
        },
    )
    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'username': 'alice',
        'email': 'alice@example.com',
        'id': 1,
    }
