import pytest
import uuid

@pytest.mark.anyio
async def test_create_spy_cat(client):
    unique_name = f"Whiskers_{uuid.uuid4().hex[:6]}"
    
    payload = {
        "name": unique_name, 
        "years_of_experience": 5,
        "breed": "Siamese",
        "salary": 5000
    }

    response = await client.post("/cats/create/", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["name"] == unique_name

@pytest.mark.anyio
async def test_list_spy_cats(client):
    res1 = await client.post("/cats/create/", json={
        "name": f"A_{uuid.uuid4().hex[:4]}", 
        "years_of_experience": 2, 
        "breed": "Siamese",
        "salary": 100
    })
    assert res1.status_code == 200, f"Setup failed: {res1.text}"

    res2 = await client.post("/cats/create/", json={
        "name": f"B_{uuid.uuid4().hex[:4]}", 
        "years_of_experience": 3, 
        "breed": "Siamese", 
        "salary": 200
    })
    assert res2.status_code == 200, f"Setup failed: {res2.text}"

    response = await client.get("/cats/")
    assert response.status_code == 200
    data = response.json()
    
    assert len(data) >= 2

@pytest.mark.anyio
async def test_patch_spy_cat_partial_update(client):
    name = f"Chameleon_{uuid.uuid4().hex[:4]}"
    create = await client.post("/cats/create/", json={
        "name": name,
        "years_of_experience": 5,
        "breed": "British Shorthair",
        "salary": 5000
    })
    cat_id = create.json()["id"]

    response = await client.patch(f"/cats/update/{cat_id}/", json={"salary": 9999})
    assert response.status_code == 200
    
    data = response.json()
    assert data["salary"] == 9999
    assert data["name"] == name 
    assert data["breed"] == "British Shorthair"
