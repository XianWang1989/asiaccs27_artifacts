# wsgi_test.py

def application(environ, start_response):
    import psycopg2
    try:
        conn = psycopg2.connect("dbname=db_name user=username password=secret host=127.0.0.1 port=5432")
        conn.close()
        status = '200 OK'
        output = b'Postgres connection success!'
    except Exception as e:
        status = '500 Internal Server Error'
        output = str(e).encode('utf-8')

    response_headers = [('Content-type', 'text/plain'), ('Content-Length', str(len(output)))]
    start_response(status, response_headers)
    return [output]
