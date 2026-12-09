#Testing Apis
from fastapi.testclient import TestClient
from main import app


client=TestClient(app)

#Test Home Api
def test_home():
    response=client.get("/")
    #Status code check
    assert response.status_code==200
    
    #Response data check
    assert response.json()=={"message":"Hello World"}
    
    
#Test Add api
def test_add():
    response=client.get("/add?a=5&b=10")
    
    
    assert response.status_code==200
    assert response.json()=={"result":15}
    
    
    