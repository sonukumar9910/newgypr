from rest_framework.response import Response
import time

def simple_response(data,status_code,status=False):
    resp_data={}
    if status_code:
        resp_data["status_code"]=status_code
    if "data" in data.keys():
        resp_data["data"]=data["data"]
    if "msg" in data.keys():
        resp_data["msg"]=data["msg"]
    
    resp_data["status"]=status

    resp_data["timestamp"]=int(time.time()*1000)
    
    

    return Response(resp_data)