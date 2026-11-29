# Load the PCell library gf180_cm_esd into KLayout:  klayout -rm scripts/pcells/load_esd_pcells.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import esd_pcells
esd_pcells.load()
