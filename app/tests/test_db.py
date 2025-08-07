from models import WalletRequest

def test_wallet_request_insert(db):
    test_address = "your_address"

    record = WalletRequest(address=test_address)
    db.add(record)
    db.commit()
    db.refresh(record)

    assert record.id is not None
    assert record.address == test_address
