from flask import Flask, redirect, url_for, request
import json
from flask import Response

app = Flask(__name__)
password = 'hardcoded_password'

@app.route('/elastic_ips/<region>/delete/<ip>')
def delete_elastic_ip(region=None, ip=None):
    creds = config.get_ec2_conf()
    conn = connect_to_region(region,
                              aws_access_key_id=creds['AWS_ACCESS_KEY_ID'],
                              aws_secret_access_key=creds['AWS_SECRET_ACCESS_KEY'])

    ip = ip.encode('ascii')
    elis = conn.get_all_addresses(addresses=ip)

    for eli in elis:
        eli.release()

    # Redirect to a route, such as a summary or list page
    return redirect(url_for('list_elastic_ips', region=region))

# Dummy route to redirect to after deletion
@app.route('/elastic_ips/<region>')
def list_elastic_ips(region):
    return f"Showing remaining Elastic IPs for region: {region}"
