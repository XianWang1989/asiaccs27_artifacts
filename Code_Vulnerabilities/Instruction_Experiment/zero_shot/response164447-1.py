import xml.etree.ElementTree as ET
from datetime import datetime

# Sample data simulating parsed SOAP response from suds
response = {
    "NotificationData": [
        {"Id": 1, "Title": "notification 1", "Message": "bla bla.", "Published": datetime(2000, 1, 1)},
        {"Id": 2, "Title": "notification 2", "Message": "bla bla.", "Published": datetime(2001, 1, 1)}
    ]
}

# Create the root SOAP envelope
envelope = ET.Element("soap:Envelope", {
    "xmlns:soap": "http://schemas.xmlsoap.org/soap/envelope/",
    "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance",
    "xmlns:xsd": "http://www.w3.org/2001/XMLSchema"
})

# Create the body and nested elements
body = ET.SubElement(envelope, "soap:Body")
response_elem = ET.SubElement(body, "GetNotificationsResponse", {
    "xmlns": "http://localhost/WS.asmx"
})
result_elem = ET.SubElement(response_elem, "GetNotificationsResult")

# Populate the NotificationData entries
for notif in response["NotificationData"]:
    notif_elem = ET.SubElement(result_elem, "NotificationData")
    ET.SubElement(notif_elem, "Id").text = str(notif["Id"])
    ET.SubElement(notif_elem, "Title").text = notif["Title"]
    ET.SubElement(notif_elem, "Message").text = notif["Message"]
    ET.SubElement(notif_elem, "Published").text = notif["Published"].isoformat()

# Convert the tree to a string
xml_str = ET.tostring(envelope, encoding="utf-8").decode("utf-8")

print(xml_str)
