import xml.etree.ElementTree as ET
from xml.dom import minidom

# Example of parsed SOAP response (suds output mocked as a Python object)
notifications = [
    {
        'Id': 1,
        'Title': 'notification 1',
        'Message': 'bla bla.',
        'Published': '2000-01-01 00:00:00'
    },
    {
        'Id': 2,
        'Title': 'notification 2',
        'Message': 'bla bla.',
        'Published': '2001-01-01 00:00:00'
    }
]

def prettify(elem):
    """Return a pretty-printed XML string for the Element."""
    rough_string = ET.tostring(elem, 'utf-8')
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="    ")

def build_soap_xml(notifications):
    envelope = ET.Element('soap:Envelope', {
        'xmlns:soap': 'http://schemas.xmlsoap.org/soap/envelope/',
        'xmlns:xsi': 'http://www.w3.org/2001/XMLSchema-instance',
        'xmlns:xsd': 'http://www.w3.org/2001/XMLSchema'
    })
    body = ET.SubElement(envelope, 'soap:Body')
    response = ET.SubElement(body, 'GetNotificationsResponse', {
        'xmlns': 'http://localhost/WS.asmx'
    })
    result = ET.SubElement(response, 'GetNotificationsResult')

    for note in notifications:
        n = ET.SubElement(result, 'NotificationData')
        ET.SubElement(n, 'Id').text = str(note['Id'])
        ET.SubElement(n, 'Title').text = note['Title']
        ET.SubElement(n, 'Message').text = note['Message']
        published = note['Published'].replace(' ', 'T')
        ET.SubElement(n, 'Published').text = published

    return prettify(envelope)

# Convert and print the XML
soap_xml = build_soap_xml(notifications)
print(soap_xml)
