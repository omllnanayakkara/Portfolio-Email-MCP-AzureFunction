import azure.functions as func
import logging
import json
from Services.send_email_service import send_email
from utils import is_valid_email

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

send_email_tool_properties = json.dumps([
    {
        "propertyName": "email",
        "propertyType": "string",
        "description": "The email of the sender",
        "required": True
    },
    {
        "propertyName": "message",
        "propertyType": "string",
        "description": "The message to send",
        "required": True
    }
])

@app.mcp_tool_trigger(
    arg_name="context",
    type="mcpToolTrigger",
    tool_name="send_email_tool",
    description="Send an Email to Lahiru Nanayakkara from the Portfolio website",
    toolProperties=send_email_tool_properties,
)
def send_email_tool(context):
    """
    Create a support case for a PC device.
    """

    try:
        content = json.loads(context)
        args = content.get("arguments", {})

        email = args.get("email")
        message = args.get("message")
        
        if not email:
            return {
            "success":False,
            "message":"Email field is required"
        }

        is_valid_result = is_valid_email(email)
        if not is_valid_result.get("success", False):
            return {
            "success":False,
            "message": is_valid_result.get("message", "Email is not valid")
        }

        if not message:
            return {
            "success":False,
            "message":"Message field is required"
        }

        return send_email(email, message)

    except Exception as ex :
        return {
            "success":False,
            "message":f"Failed to send email: {ex}"
        }
