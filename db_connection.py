
import mysql.connector
import streamlit as st

def get_connection():

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345",
            database="urban_pulse_db"
        )

        return connection

    except mysql.connector.Error as error:
        st.error(f"MySQL connection failed: {error}")
        return None