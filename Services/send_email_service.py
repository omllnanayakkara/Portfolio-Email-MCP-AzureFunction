import os
from azure.eventgrid import EventGridPublisherClient
from azure.eventgrid import EventGridEvent
from azure.core.credentials import AzureKeyCredential

endpoint = os.environ.get("EVENTGRID_TOPIC_ENDPOINT", "")
endpoint_key = os.environ.get("EVENTGRID_TOPIC_ACCESS_KEY", "")

def send_email(email:str, message:str):

    try:
        credential = AzureKeyCredential(key=endpoint_key);
        client = EventGridPublisherClient(endpoint, credential)
        
        event = EventGridEvent(
            subject="NewEmailReceived",
            event_type="EmailReceived",
            data_version="1.0",
            data={
                "Sender":email,
                "Message":message
            }
        )

        client.send(events=[event])

        return {
            "success":True,
            "message":f"Email sent successfully."
        }
    
    except Exception as ex:
        return {
            "success":False,
            "message":f"Failed to send email: {ex}"
        }
