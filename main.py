import pandas as pd


df = pd.read_csv("hotels.csv",
                 dtype={"id": str, "capacity": str})
df_cards = pd.read_csv("cards.csv",
                       dtype=str).to_dict(orient="records")
df_card_security = pd.read_csv("card_security.csv", dtype=str)


class Hotel:
    def __init__(self, hotel_id):
        self.hotel_id = hotel_id
        self.hotel_name = df.loc[df["id"] == self.hotel_id, "name"].squeeze()


    def book(self):
        """Book a hotel by changing its availability to no"""
        df.loc[df["id"] == self.hotel_id, "available"] = "no"
        df.to_csv("hotels.csv", index=False)


    def available(self):
        """Check if hotel is available or not"""
        availability = df.loc[df['id'] == self.hotel_id, 'available'].squeeze()
        if availability == 'yes':
            return True
        else:
            return False




class ReservationTicket:
    def __init__(self, customer_name, hotel_object):
        self.customer_name = customer_name
        self.hotel = hotel_object


    def generate(self):
        """Generates the ticket of reservation."""
        content = f"""
        Thanks for your reservation!
        Here are your booking details:
        Name: {self.customer_name}
        Hotel: {self.hotel.hotel_name}
        """
        return content


class CreditCard:
    def __init__(self, number):
        self.number = number


    def validate(self, holder, expiration, cvc):
        """Validate if card details correct or wrong"""
        card_detail = {"number": self.number,
                        "expiration": expiration,
                        "cvc": cvc,
                        "holder": holder}

        if card_detail in df_cards:
            return True
        else:
            return False


class CardSecurity(CreditCard):
    def authenticate(self, password):
        security_pass = df_card_security.loc[df_card_security["number"] == self.number,
                        "password"].squeeze()
        if security_pass == password:
            return True
        else:
            return False


print(df)
hotelID = input("Enter hotel ID: ")
hotel = Hotel(hotelID)
if hotel.available():
    user_creditcard = CardSecurity(number="1234")
    holder_name = input("Enter holder name on card: ")
    expiry_date = input("enter expiration date: ")
    cvc_code = input("enter cvc: ")
    if user_creditcard.validate(holder=holder_name, expiration=expiry_date, cvc=cvc_code):
        user_card_pass = input("Enter the password: ")
        if user_creditcard.authenticate(password=user_card_pass):
            hotel.book()
            name = input("Enter your name: ")
            reservation_ticket = ReservationTicket(customer_name=name,
                                                   hotel_object=hotel)
            print(reservation_ticket.generate())
        else:
            print("Card authentication failed.")
    else:
        print("There is a problem with card data.")
else:
    print("Sorry, Hotel is not available.")
