from flask import Flask, request, Response, jsonify, render_template
import json
from alkuluku import *

app = Flask(__name__)
'''
@app.route('/airport/icao')
def airport(icao):
    try:
        sql ""
'''

@app.route('/alkuluku/alkuluku')
def alkuluku():
    onAlkuluku = True
    for n in range(2, numero):
        if numero % n == 0:
            onAlkuluku = False
            break
    return alkuluku



@app.errorhandler(404)
def page_not_found(virhe):
    vastaus = {
        "status": "404",
        "teksti": "Virheellinen päätepiste"
    }
    jsonvast = json.dumps(vastaus)
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)