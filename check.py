from http.client import HTTPConnection
import json,sys

def request(path,code,body=None):
    c=HTTPConnection('127.0.0.1',8000,timeout=35)
    c.request('GET' if body is None else 'POST',path,json.dumps(body) if body is not None else None,{'Content-Type':'application/json'})
    r=c.getresponse()
    data=json.load(r)
    print(path,r.status,list(data['paths']) if 'paths' in data else str(data)[:150])
    assert r.status==code
    c.close()
    return data

request('/openapi.json',200)
if sys.argv[1]=='main':
    assert request('/generate',200,{'text':'I am learning'})['generated_text'].startswith('I am learning')
    request('/generate',422,{})
    request('/absent',404)
else:
    for text in ['The house is blue.','Good morning!']:
        result=request('/translate',200,{'text':text})['german']
        assert result and result!=text
    request('/translate',422,{'text':'  '})
    request('/translate',422,{'text':1})
