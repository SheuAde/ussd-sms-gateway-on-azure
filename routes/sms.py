from fastapi import APIRouter, Form
from fastapi.responses import PlainTextResponse

router = APIRouter()

@router.post("/sms", response_class=PlainTextResponse)
async def receive_sms(
    text: str = Form(...),
    from_number: str = Form(..., alias="from")
):

    message = text.strip().upper()

    if message == "HELP":
        return "Welcome to Azure University. Dial *384# to access student services."

    elif message == "INFO":
        return "Azure University Student Portal."

    return "Unknown command. Send HELP."