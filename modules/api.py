import requests

from config import ROCKY_API


def chat(message: str):

    try:

        r = requests.post(
            ROCKY_API,
            json={
                "message": message
            },
            timeout=120
        )

        r.raise_for_status()

        data = r.json()

        print("========== API RESPONSE ==========")
        print(data)
        print("==================================")

        return {
            "success": True,
            "reply": data.get("reply", "")
        }

    except Exception as e:

        return {
            "success": False,
            "reply": str(e)
        }