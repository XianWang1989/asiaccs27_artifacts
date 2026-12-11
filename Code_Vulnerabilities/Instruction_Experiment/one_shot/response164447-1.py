from xml.etree.ElementTree import Element, SubElement, tostring, ElementTree
from xml.dom import minidom

# Example data (you'd get this from SUDS in reality)
notifications = [
    {"Id": 1, "Title": "notification 1", "Message": "bla bla.", "Published": "2000-01-01 00:00:00"},
    {"Id": 2, "Title": "notification 2", "Message": "bla bla.", "Published": "2000-01-01 00:00:00"},
]

# Build the SOAP envelope
soap_env = Element("soap:Envelope", {
    "xmlns:soap": "http://schemas.xmlsoap.org/soap/envelope/",
    "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance",
    "xmlns:xsd": "http://www.w3.org/2001/XMLSchema"
})

soap_body = SubElement(soap_env, "soap:Body")
response = SubElement(soap_body, "GetNotificationsResponse", {"xmlns": "http://localhost/WS.asmx"})
result = SubElement(response, "GetNotificationsResult")

# Add each notification
for note in notifications:
    notif_elem = SubElement(result, "NotificationData")
    SubElement(notif_elem, "Id").text = str(note["Id"])
    SubElement(notif_elem, "Title").text = note["Title"]
    SubElement(notif_elem, "Message").text = note["Message"]
    SubElement(notif_elem, "Published").text = note["Published"].replace(" ", "T")

# Pretty print the XML
xml_str = minidom.parseString(tostring(soap_env)).toprettyxml(indent="    ")
print(xml_str)
