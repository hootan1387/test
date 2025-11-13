# import sys, os
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))

# from fastapi.testclient import TestClient
# from app import app

# client = TestClient(app)
import pytest
from httpx import AsyncClient



# def test_created_data_name_none_and_price_none():
#     res = client.post('/product', data={'name' : None , 'price': None})
#     assert res.status_code == 400
#     assert res.json() == {'detail': ['producs name is required', 'producs price is required']}

# def test_created_data_name_none_and_price_zero():
#     res = client.post('/product', data={'name' : None , 'price': '0'})
#     assert res.status_code == 400
#     assert res.json() == {'detail': ['producs name is required', 'producs price should be greater than 0']}

# def test_created_data_name_none_and_price_below_10():
#     res = client.post('/product', data={'name' : None , 'price': '9'})
#     assert res.status_code == 400
#     assert res.json() == {'detail': ['producs name is required', 'product price should be greater than 10']}

# def test_created_data_name_none_and_price_ok():
#     res = client.post('/product', data={'name' : None , 'price': '10'})
#     assert res.status_code == 400
#     assert res.json() == {'detail':['producs name is required']}

# def test_created_data_name_below_3_and_price_none():
#     res = client.post('/product', data={'name' : 'ab' , 'price': None})
#     assert res.status_code == 400
#     assert res.json() == {'detail': ['producs name should be at least 3 characters long', 'producs price is required']}

# def test_created_data_name_below_3_and_price_0():
#     res = client.post('/product', data={'name' : 'ab' , 'price': '0'})
#     assert res.status_code == 400
#     assert res.json() == {'detail': ['producs name should be at least 3 characters long', 'producs price should be greater than 0']}

# def test_created_data_name_below_3_and_price_below_10():
#     res = client.post('/product', data={'name' : 'ab', 'price' : '9'})
#     assert res.status_code == 400
#     assert res.json() == {'detail' : ['producs name should be at least 3 characters long', 'product price should be greater than 10']}

# def test_created_data_name_below_3_and_price_ok():
#     res = client.post('/product', data={'name' : 'ab' , 'price' : '10'})
#     assert res.status_code == 400
#     assert res.json() == {'detail' : ['producs name should be at least 3 characters long']}

# def test_created_data_name_ok_and_price_none():
#     res = client.post('/product', data = {'name' : 'abc', 'price' : None})
#     print (res.json())
#     assert res.status_code == 400
#     assert res.json() == {'detail' : ['producs price is required']}

# def test_created_data_name_ok_and_price_0():
#     res = client.post('/product', data = {'name': 'abc', 'price' : '0'})
#     assert res.status_code == 400
#     assert res.json() == {'detail' : ['producs price should be greater than 0']}

# def test_created_data_name_ok_and_price_below_10():
#     res = client.post('/product', data = {'name': 'abc', 'price' : '9'})

#     assert res.status_code == 400
#     assert res.json() == {'detail': ['product price should be greater than 10']}

# def test_created_data_name_ok_and_price_ok():
#     res = client.post('/product', data = {'name': 'abc', 'price' : '10'})
#     assert res.status_code == 200
#     assert res.json() == {'message' : 'product created successfully'}

# def test_root():
#     res =  client.post("/", data={"name": "abc", "price": 10})
#     assert res.json() == {"message": "hello World"}
#     assert res.status_code == 200


@pytest.mark.asyncio
async def test_created_data_name_none_and_price_none(async_client = AsyncClient):
    res = await async_client.post(url='/product', data={'name' : None , 'price': None})
    # res = await async_client.post('/product', data={'name' : None , 'price': None})
    assert res.status_code == 400
    assert res.json() == {'detail': ['producs name is required', 'producs price is required']}

@pytest.mark.asyncio
async def test_created_data_name_none_and_price_0(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : None , 'price': '0'})
    assert res.status_code == 400
    assert res.json() == {'detail': ['producs name is required', 'producs price should be greater than 0']}

@pytest.mark.asyncio
async def test_created_data_name_none_and_price_below_10(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : None , 'price': '9'})
    assert res.status_code == 400
    assert res.json() == {'detail': ['producs name is required', 'product price should be greater than 10']}

@pytest.mark.asyncio
async def test_created_data_name_none_and_price_ok(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : None , 'price': '10'})
    assert res.status_code == 400
    assert res.json() == {'detail':['producs name is required']}

@pytest.mark.asyncio
async def test_created_data_name_below_3_and_price_none(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : 'ab' , 'price': None})
    assert res.status_code == 400
    assert res.json() == {'detail': ['producs name should be at least 3 characters long', 'producs price is required']}

@pytest.mark.asyncio
async def test_created_data_name_below_3_and_price_0(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : 'ab' , 'price': '0'})
    assert res.status_code == 400
    assert res.json() == {'detail': ['producs name should be at least 3 characters long', 'producs price should be greater than 0']}

@pytest.mark.asyncio
async def test_created_data_name_below_3_and_price_below_10(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : 'ab', 'price' : '9'})
    assert res.status_code == 400
    assert res.json() == {'detail' : ['producs name should be at least 3 characters long', 'product price should be greater than 10']}

@pytest.mark.asyncio
async def test_created_data_name_below_3_and_price_ok(async_client = AsyncClient):
    res = await async_client.post('/product', data={'name' : 'ab' , 'price' : '10'})
    assert res.status_code == 400
    assert res.json() == {'detail' : ['producs name should be at least 3 characters long']}

@pytest.mark.asyncio
async def test_created_data_name_ok_and_price_none(async_client = AsyncClient):
    res = await async_client.post('/product', data = {'name' : 'abc', 'price' : None})
    print (res.json())
    assert res.status_code == 400
    assert res.json() == {'detail' : ['producs price is required']}

@pytest.mark.asyncio
async def test_created_data_name_ok_and_price_0(async_client = AsyncClient):
    res = await async_client.post('/product', data = {'name': 'abc', 'price' : '0'})
    assert res.status_code == 400
    assert res.json() == {'detail' : ['producs price should be greater than 0']}

@pytest.mark.asyncio
async def test_created_data_name_ok_and_price_below_10(async_client = AsyncClient):
    res = await async_client.post('/product', data = {'name': 'abc', 'price' : '9'})

    assert res.status_code == 400
    assert res.json() == {'detail': ['product price should be greater than 10']}

@pytest.mark.asyncio
async def test_created_data_name_ok_and_price_ok(async_client = AsyncClient):
    res = await async_client.post('/product', data = {'name': 'abc', 'price' : '10'})
    assert res.status_code == 200
    assert res.json() == {'message' : 'product created successfully'}

