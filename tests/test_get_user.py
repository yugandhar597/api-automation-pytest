from api.api_client import ApiClient

def test_get_users(api_client):
    response = api_client.get()
    assert response.status_code == 200


def test_get_users_content_length(api_client):
    response = api_client.get()
    assert response.headers["Content-Length"] == "1847"


    # # response = requests.get("https://jsonplaceholder.typicode.com/users")
    # print(f"Yugandhar *******  \n {response.status_code}")
    # print(response.headers["Content-Length"])
    # # print(response.text)
    # # print(response.json())
    # assert response.ok, f"Failed with status {response.status_code}: {response.text}"