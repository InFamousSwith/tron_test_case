from fastapi import HTTPException
from tronpy import Tron
from tronpy.exceptions import AddressNotFound


def get_wallet_info(address: str):
    client = Tron()
    try:
        account = client.get_account(address)
    except AddressNotFound:
        raise HTTPException(status_code=404, detail="Wallet not found on Tron network.")
    resource = client.get_account_resource(address)

    return {
        "address": address,
        "balance": account.get("balance", 0) / 1_000_000,
        "energy": resource.get("EnergyLimit", 0),
        "bandwidth": resource.get("free_net_limit", 0)
    }
