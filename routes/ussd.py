from fastapi import APIRouter, Request, Response
from fastapi.responses import PlainTextResponse

router = APIRouter()

@router.post("/ussd")
async def ussd(request: Request):

    form = await request.form()

    text = form.get("text", "")

    if text == "":

        message = (
            "CON Welcome to AgriConnect\n"
            "1. Register Farmer\n"
            "2. Weather Forecast\n"
            "3. Crop Prices\n"
            "4. Fertilizer Tips\n"
            "5. Report Pest Attack\n"
            "6. Contact Extension Officer"
        )

    # -----------------------------
    # REGISTER FARMER
    # -----------------------------

    elif text == "1":

        message = "CON Enter your full name"

    elif text.startswith("1*") and len(text.split("*")) == 2:

        message = "CON Enter your farm location"

    elif text.startswith("1*") and len(text.split("*")) == 3:

        data = text.split("*")

        fullname = data[1]
        location = data[2]

        # Later save to Azure SQL

        message = (
            f"END Registration Successful.\n"
            f"Farmer: {fullname}\n"
            f"Location: {location}"
        )

    # -----------------------------
    # WEATHER
    # -----------------------------

    elif text == "2":

        message = (
            "END Today's Forecast\n"
            "Sunny\n"
            "29°C\n"
            "20% chance of rain"
        )

    # -----------------------------
    # MARKET PRICES
    # -----------------------------

    elif text == "3":

        message = (
            "END Crop Prices\n"
            "Maize - ₦75,000/ton\n"
            "Rice - ₦92,000/ton\n"
            "Cassava - ₦40,000/ton"
        )

    # -----------------------------
    # FARMING TIPS
    # -----------------------------

    elif text == "4":

        message = (
            "END Tip:\n"
            "Apply NPK fertilizer 2 weeks after planting."
        )

    # -----------------------------
    # REPORT PEST
    # -----------------------------

    elif text == "5":

        message = (
            "CON Enter pest name"
        )

    elif text.startswith("5*"):

        pest = text.split("*")[1]

        message = (
            f"END Report received.\n"
            f"Pest: {pest}\n"
            f"Our officers will investigate."
        )

    # -----------------------------
    # CONTACT
    # -----------------------------

    elif text == "6":

        message = (
            "END Extension Officer\n"
            "08012345678"
        )

    else:

        message = "END Invalid Option"

    return Response(
        content=message,
        media_type="text/plain"
    )