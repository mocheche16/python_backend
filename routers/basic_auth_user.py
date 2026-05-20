
#! Autentificación

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2AuthorizationCodeBearer

app:FastAPI = FastAPI()
oauth2:OAuth2AuthorizationCodeBearer = OAuth2AuthorizationCodeBearer(tokenURL ="login")
#Auth -> Estrategia de autentificación (estandar)
#Bearer -> Metodo de autenficación por token

class User(BaseModel):
    username: str
    full_name: str
    email: str
    disable: bool
    
class UserDB(User):
    password:str
    
user_db = {
    "Moises":{
        "username":"mocheche",
        "full_name":"moises mejia",
        "email":"moises.mejia1614@gmail.com",
        "disable":False,
        "password":"123456"
        
    },
    "Esteban":{
        "username":"esteban16",
        "full_name":"esteban montoya",
        "email":"esteban2006@gmail.com",
        "disable":False,
        "password":"1234567"
        
        }
}


def search_user_db(user_key:str):
    if user_key in user_db:
        return UserDB(**user_db[user_key])
    
    
def search_user_db(user_key:str):
    if user_key in user_db:
        return User(**user_db[user_key])
    
@app.post("/login")    
    
    
async def login(form:OAuth2PasswordBearer = Depends ()):
    user_db = user_db.get(form.username)
    
    if not user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="El usuario no es correcto")
    
    user = search_user_db(form.username)
    
    if not form.password == user.password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="La contraseña no es correcta")
    
    return {"acces_token":user.username, "toekn_type":"bearer"}


#######################################################################################
async def current_user(token:str = Depends(oauth2)):
    user =search_user(token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales de autentificación invalidas")
   
    if user.disable:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="El usuario no tiene plata pa pagar la suscripción")
    
    return user

@app.get("/user/me")
async def me(user:user = Depends(current_user)):
    return use
    