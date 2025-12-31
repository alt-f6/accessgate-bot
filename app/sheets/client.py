import gspread
from google.oauth2.service_account import Credentials

def get_sheet(gsheet_id: str, creds_file: str):
    scopes = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = Credentials.from_service_account_file(creds_file, scopes=scopes)
    gc = gspread.authorize(creds)
    sh = gc.open_by_key(gsheet_id)
    return sh