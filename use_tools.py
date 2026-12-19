import shop_tools
import datetime

print(f"Bill date: {datetime.date.today()}")
print(f"Total with GST: {shop_tools.add_gst(500)}")
 