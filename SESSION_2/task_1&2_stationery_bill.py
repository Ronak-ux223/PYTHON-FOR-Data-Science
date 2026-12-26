"""
Name : Ronak
Today_date : 26 dec 2026
"""


notebook_qty = 5
notebook_rate = 62
pen_box_qty = 2
pen_box_rate = 148
file_qty = 1
file_rate = 165

# Amount for notebooks
print("Notebook amount:", notebook_qty * notebook_rate)
# Amount for pen boxes
print("Pen box amount:", pen_box_qty * pen_box_rate)
# Amount for files
print("File amount:", file_qty * file_rate)

#  Task 2 
print()
print("Task 2: Discount, GST and Final Bill")

subtotal = notebook_qty * notebook_rate + pen_box_qty * pen_box_rate + file_qty * file_rate
discount_rate = 0.05
discount_amount = subtotal * discount_rate
gst_rate = 0.05
after_discount = subtotal - discount_amount
gst_amount = after_discount * gst_rate
final_bill = after_discount + gst_amount

print("Subtotal:", subtotal)
print("Discount rate:", discount_rate)
print("Discount amount:", discount_amount)
print("GST rate:", gst_rate)
print("Final bill:", final_bill)

notebook_rate = 64
subtotal = notebook_qty * notebook_rate + pen_box_qty * pen_box_rate + file_qty * file_rate
discount_amount = subtotal * discount_rate
after_discount = subtotal - discount_amount
gst_amount = after_discount * gst_rate
final_bill = after_discount + gst_amount
print("Final bill with new notebook rate:", final_bill)

bill_status = 0
print("Bill status:", bill_status)
bill_status = "PAID"
print("Bill status:", bill_status)