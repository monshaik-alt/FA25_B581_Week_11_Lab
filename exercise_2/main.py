from lxml import etree  # Importing the lxml library's etree module for XML handling
from pathlib import Path  # Importing Path from pathlib to manage file paths

# Define the directory where the XML file will be saved
data_dir = Path.cwd() / 'data'

# Define the file path for the output XML file
sample_xml_output_file = data_dir / 'exercise_2a.xml'

root = etree.Element('Patient')
patient1 = etree.SubElement(root, "patient", attrib={"id": "003"})

first_name1 = etree.SubElement(patient1, "first_name")
first_name1.text = "Alice"

last_name1 = etree.SubElement(patient1, "last_name")
last_name1.text = "Johnson"

age1 = etree.SubElement(patient1, "age")
age1.text = "29"

gender1 = etree.SubElement(patient1, "gender")
gender1.text = "Female"

diagnosis1 = etree.SubElement(patient1, "diagnosis")
diagnosis1.text = "Asthma"

medications1 = etree.SubElement(patient1, "medications")
med1 = etree.SubElement(medications1, "medication")
med1.text = "Albuterol"
med2 = etree.SubElement(medications1, "medication")
med2.text = "Montelukast"

patient2 = etree.SubElement(root, "patient", attrib={"id": "004"})

first_name2 = etree.SubElement(patient2, "first_name")
first_name2.text = "Carlos"

last_name2 = etree.SubElement(patient2, "last_name")
last_name2.text = "Ramirez"

age2 = etree.SubElement(patient2, "age")
age2.text = "52"

gender2 = etree.SubElement(patient2, "gender")
gender2.text = "Male"

diagnosis2 = etree.SubElement(patient2, "diagnosis")
diagnosis2.text = "Hyperlipidemia"

medications2 = etree.SubElement(patient2, "medications")
med3 = etree.SubElement(medications2, "medication")
med3.text = "Atorvastatin"
med4 = etree.SubElement(medications2, "medication")
med4.text = "Ezetimibe"

tree = etree.ElementTree(root)

with open(sample_xml_output_file, "wb") as file:
    file.write(etree.tostring(tree, pretty_print=True, xml_declaration=True, encoding='UTF-8'))