import streamlit as st

# restaurant billing system
#Burger
st.title("Your order is here")
menuitem={ "burger":100, "coffee":60, "coldrink":20, "pizza": 280}

orderitem={}                # waiter dictionary to record the order

def menudisplay():
    for item in menuitem.items():    # ==> [ ("burger", 100), ("coffee", 60) ]
       print(f" Menu Item: {item[0]} and price : {item[1]}")



def order_add():

    user_item=st.text_input("Enter the name of the item for the order:").lower()
    

    if user_item in menuitem:
        user_quantity = st.text_input("enter quantity:")
        st.write("item: ",user_item ,"quantity: ",user_quantity)

        if user_quantity > 0:       # quantity can't be zero

            # updating the order list or insert the new order items in dictionary
            if user_item not in orderitem:
                orderitem[ user_item  ] = user_quantity    # order info

            else:
                orderitem[ user_item] += user_quantity

            print(orderitem)




order_add()
order_add()

#menudisplay()




