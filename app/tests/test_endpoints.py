from unittest.mock import MagicMock
import tron_client


def test_post_wallet_with_mock(client, monkeypatch):
    mock_response = {
        "address": "your_address",
        "balance": 1000,
        "bandwidth": 200,
        "energy": 50
    }

    mock_function = MagicMock(return_value=mock_response)
    monkeypatch.setattr(tron_client, "get_wallet_info", mock_function)

    response = client.post("/wallet", json={"address": mock_response["address"]})
    
    assert response.status_code == 200
    assert response.json() == mock_response
    mock_function.assert_called_once_with(mock_response["address"])

def test_get_requests(client):
    response = client.get("/get_last_requests?limit=5")
    
    assert response.status_code == 200
    assert isinstance(response.json(), list)
