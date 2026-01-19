import xml.etree.ElementTree as ET
import json

def parse_sms(xml_file='modified_sms_v2.xml'):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    transactions = []
    for sms in root.findall('sms'):
        transaction = {
            'id': sms.find('id').text,
            'type': sms.find('type').text,
            'amount': float(sms.find('amount').text),
            'sender': sms.find('sender').text,
            'receiver': sms.find('receiver').text,
            'timestamp': sms.find('timestamp').text
        }
        transactions.append(transaction)

    with open('dsa/transactions.json', 'w') as f:
        json.dump(transactions, f, indent=4)

    return transactions

if __name__ == "__main__":
    transactions = parse_sms()
    print(f"Parsed {len(transactions)} transactions.")