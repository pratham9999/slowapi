from main import SlowAPI


slowapi=SlowAPI()

@slowapi.get("/users")
def get_users(req,res):
    res['status_code'] = "664 OK"
    res["headers"]=[]
    res['text']="['pratham']"