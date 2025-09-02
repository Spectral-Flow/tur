try:
    import docx
    doc = docx.Document('/workspace/make-it-download-ready.docx')
    print('Content of make-it-download-ready.docx:')
    for para in doc.paragraphs:
        print(para.text)
except Exception as e:
    print(f"Error reading DOCX file: {e}")
    print("Trying with zipfile to extract raw content...")
    try:
        import zipfile
        import xml.etree.ElementTree as ET
        
        with zipfile.ZipFile('/workspace/make-it-download-ready.docx', 'r') as zip_file:
            # Extract the main document content
            document_xml = zip_file.read('word/document.xml')
            # Parse the XML
            root = ET.fromstring(document_xml)
            # Extract text content
            for elem in root.iter():
                if elem.text and elem.tag.endswith('t'):
                    print(elem.text)
    except Exception as e2:
        print(f"Error reading DOCX with zipfile: {e2}")