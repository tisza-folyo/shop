import sys
sys.path.append('D:/@egyetem/4 .félév/python/Beadando_1/API/data')

from schemas.schema import User, Basket, Item
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi import FastAPI, HTTPException, Request, Response, Cookie
from fastapi import APIRouter

from data.filereader import (
    get_user_by_id,
    get_basket_by_user_id,
    get_all_users,
    get_total_price_of_basket
)
from data.filehandler import (
    add_user,
    add_basket,
    add_item_to_basket,
    save_json,
    load_json
)



routers = APIRouter()

@routers.post('/adduser', response_model=User)
def adduser(user: User) -> User:
    if user.id < 0:
        raise HTTPException(status_code=400, detail="ID must be non-negative")
    add_user(dict(user))
    return JSONResponse(content=user.model_dump(), status_code=200)

@routers.post('/addshoppingbag')
def addshoppingbag(userid: int) -> str:
    try:
        user = get_user_by_id(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")
    try:
        baskets = get_basket_by_user_id(user["id"])
    except Exception:
        new_basket = {
            "id": 100+userid,
            "user_id": user["id"],
            "items": []  
        }
        add_basket(new_basket)
        return JSONResponse(content={"message": "Shopping bag created successfully"}, status_code=200)
    new_basket = {
        "id": baskets[-1]["id"]+1,
        "user_id": user["id"],
        "items": []  
    }
    add_basket(new_basket)
    return JSONResponse(content={"message": "Shopping bag created successfully"}, status_code=200)

@routers.post('/additem', response_model=Basket)
def additem(userid: int, item: Item) -> Basket:
    try:
        user = get_user_by_id(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")
        
    try:
        basket = get_basket_by_user_id(user["id"])
    except Exception:
        raise HTTPException(status_code=404, detail="Basket not found")
    add_item_to_basket(user["id"],dict(item))

    return JSONResponse(content=basket[0], status_code=200)

@routers.put('/updateitem')
def updateitem(userid: int, itemid: int, updateItem: Item) -> Basket:
    data = load_json()
    try:
        user = get_user_by_id(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")
    
    for b in data["Baskets"]:
        for i in b["items"]:
            if(i["item_id"] == itemid):
                i.update(dict(updateItem))
                save_json(data)
                return JSONResponse(content=b, status_code=200)
    raise HTTPException(status_code=404, detail="Basket not found")
    
    

@routers.delete('/deleteitem')
def deleteitem(userid: int, itemid: int) -> Basket:
    data = load_json()
    try:
        user = get_user_by_id(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")
    try:
        baskets = get_basket_by_user_id(user["id"])
    except Exception:
        raise HTTPException(status_code=404, detail="Basket not found")
    
    for b in data["Baskets"]:
        for i in b["items"]:
            if(i["item_id"] == itemid):
                b["items"].remove(i)
                save_json(data)
                return JSONResponse(content=b, status_code=200)
    raise HTTPException(status_code=404, detail="Item not found")
@routers.get('/user')
def user(userid: int) -> User:
    try:
        user = get_user_by_id(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")
    return JSONResponse(content=user, status_code=200)

@routers.get('/users')
def users() -> list[User]:
    try:
        users = get_all_users()
    except ValueError as e:
        raise HTTPException(status_code=404, detail=e)
    return JSONResponse(content=users, status_code=200)

@routers.get('/shoppingbag')
def shoppingbag(userid: int) -> list[Item]:
    try:
        user = get_user_by_id(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="User not found")
    try:
        baskets = get_basket_by_user_id(user["id"])
    except Exception:
        raise HTTPException(status_code=404, detail="Basket not found")
    
    bag = [i for i in baskets[0]["items"]]
    return JSONResponse(content=bag, status_code=200)

@routers.get('/getusertotal')
def getusertotal(userid: int) -> float:
    try:
        total = get_total_price_of_basket(userid)
    except Exception:
        raise HTTPException(status_code=404, detail="Basket not found")
    return JSONResponse(content=total, status_code=200)



