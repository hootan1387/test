from fastapi import FastAPI, HTTPException, Form, Depends
from pydantic import BaseModel, field_validator
from typing import Annotated
from contextlib import asynccontextmanager 

@asynccontextmanager
async def lifespan(app : FastAPI):
    None

app = FastAPI()



class product_model(BaseModel):
    name : str|None
    price :  str|None

    @field_validator('price')
    def check_price(cls, value):
        if value == '' or value is None:
            raise ValueError('producs price is required ,')
        elif int(value) <= 0:
            raise ValueError('producs price should be greater than 0 ,')
        elif int(value) > 0 and int(value) < 10:
            raise ValueError('product price should be greater than 10 ,')
        return value
    
    @field_validator('name')
    def check_name(cls, value):
        if value == '' or value is None:
            raise ValueError('producs name is required ,')
        elif len(value) < 3:
            raise ValueError('producs name should be at least 3 characters long ,')
        
        return value

def get_product_data(
        name : Annotated[str|None, Form()]=None,
        price : Annotated[str|None, Form()]=None
):
    try:
        return product_model(name=name, price=price)
    except ValueError as e:
        errors = []
        for error in e.errors():
            generated_error = (error['msg'].split(',')[1].strip())
            errors.append(generated_error)
        raise HTTPException(status_code=400, detail=errors)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# @app.post("/")
# async def root(data:product_model = Depends(get_product_data)):
#     try:
#         return {"message": "hello world"}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=e)
      
    
@app.post('/product')
def create_product(product_data: product_model = Depends(get_product_data)):
        product_data = dict(product_data)
        # if product_data['price'] < 10 and product_data['price'] > 0:
        #     raise HTTPException(status_code=400, detail='product price should be greater than 10')
        # elif product_data['price'] == 0:
        #     raise HTTPException
        # elif product_data['price'] >= 10:
        return {'message': 'product created successfully'}

