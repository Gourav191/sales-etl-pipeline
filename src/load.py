import psycopg
from db import get_connection

def load_to_db(df,report):
    conn=get_connection()
    if conn is None:
        return
    try:
        cursor=conn.cursor()
    except psycopg.Error as e:
        print(f"Failed to create cursor: {e}")
        report.error_message=str(e)
        report.status = "FAILED"
        conn.close()
        return
    query="INSERT INTO SALES_DATA(OrderID,Customer,City,Product,Category,Quantity,Price,Sales,Profit,OrderDate) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    try:
        for row in df.itertuples(index=False):
            cursor.execute(query,(
                row.OrderID,
                row.Customer,
                row.City,
                row.Product,
                row.Category,
                row.Quantity,
                row.Price,
                row.Sales,
                row.Profit,
                row.OrderDate,
            ))
        conn.commit()
        print("Data inserted successfully")
        report.records_inserted=len(df)
        report.status="SUCCESS"
    except psycopg.Error as e:
        print(f"Failed to insert data: {e}")
        conn.rollback()
        print("DB rolled back")
        report.error_message=str(e)
        report.status = "FAILED"
    finally:
        cursor.close()
        conn.close()