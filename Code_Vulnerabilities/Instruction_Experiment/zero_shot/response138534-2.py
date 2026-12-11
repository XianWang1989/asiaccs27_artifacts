@app.route('/elastic_ips/<region>')
def show_elastic_ips(region):
    # logic to list elastic IPs
    return render_template('elastic_ips.html', region=region)
