import streamlit as st
import pandas as pd
from datetime import datetime

# Data storage
if 'locations' not in st.session_state:
    st.session_state.locations = {
        'Principal office': 'Block-0, In front of Main Gate',
        'Library': 'Block-1, Take left from principal office',
        'Electrical, Civil, Computer Dept': 'Block-2, straight from library', 
        'Civil Drawing Hall': 'Block-3, In front of computer dept.',
        'Mech. Drawing Hall': 'Block-4, Near to student store',
        'Student Store': 'Block-5, Near mech. workshop',
        'Mech. Engg., Applies Mechanics,LLA office' : 'Block-6, Near cricket ground',
        'Chemical Engg., Rubber, Plastic' : 'Block-7, Near Block 6',
        'Textile Technology' : 'Block-8, Near Hostel Block',
        'E.C. Engg. Dept.' : 'Block-9, Near textile dept.',
        'Annexe Building' : 'Block-10, Near big chimney'
    }

if 'store_stock' not in st.session_state:
    st.session_state.store_stock = {
        'Notebook': 50,
        'Pen': 100,
        'Graphs': 200,
        'Ldce file': 30
    }

if 'lost_found' not in st.session_state:
    st.session_state.lost_found = []

# Title
st.title("LDCE Campus App")
st.write("For Freshers - Navigation + Store + Lost & Found")

# Sidebar menu
page = st.sidebar.selectbox("Select Feature:", ["Campus Navigation", "Store Stock", "Lost & Found"])

# 1. Campus Navigation
if page == "Campus Navigation":
    st.header("Find Classroom/Lab")
    
    search = st.text_input("Search location:")
    
    if search:
        found = False
        for name, loc in st.session_state.locations.items():
            if search.lower() in name.lower():
                st.success(f"{name}: {loc}")
                found = True
        
        if not found:
            st.write("Not found. Try: LHC, Library, Canteen")
    
    st.subheader("All Locations")
    for name, loc in st.session_state.locations.items():
        st.write(f"• {name}: {loc}")

# 2. Store Stock  
if page == "Store Stock":
    st.header("Student Store Stock")
    
    search_item = st.text_input("Search item:")
    
    if search_item:
        for item, qty in st.session_state.store_stock.items():
            if search_item.lower() in item.lower():
                st.write(f"{item}: {qty} available")
    
    st.subheader("All Items")
    for item, qty in st.session_state.store_stock.items():
        st.write(f"• {item}: {qty} pcs")

# 3. Lost & Found
if page == "Lost & Found":
    st.header("Lost & Found")
    
    # Report new item
    st.subheader("Report Item")
    item_type = st.radio("Lost or Found?", ["Lost", "Found"])
    item_name = st.text_input("Item name:")
    location = st.text_input("Location:")
    
    if st.button("Report"):
        if item_name:
            st.session_state.lost_found.append({
                'type': item_type,
                'item': item_name,
                'location': location,
                'date': str(datetime.now())[:16]
            })
            st.success("Reported!")
    
    # Show all reports
    st.subheader("All Reports")
    for i, report in enumerate(st.session_state.lost_found):
        st.write(f"**{report['type']}**: {report['item']} at {report['location']} ({report['date']})")
    
    # Search found items
    st.subheader("Search Found Items")
    search_found = st.text_input("Search found items:")
    if search_found:
        for report in st.session_state.lost_found:
            if report['type'] == 'Found' and search_found.lower() in report['item'].lower():
                st.write(f"Found: {report['item']} at {report['location']}")

st.sidebar.markdown("---")
