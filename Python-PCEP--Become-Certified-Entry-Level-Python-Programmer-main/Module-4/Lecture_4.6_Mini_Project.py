## Age based price calculator
## < 8: 50%, 8-14: 40%, 14-18: 25%, above 65: 10%


age = 35
ticket_price = 20

if age < 18:
    print ('You are under 18')

    if age > 14:
        discount = 0.25 * ticket_price
        ticket_price -= discount

    elif age > 8:
        discount = 0.40 * ticket_price
        ticket_price -= discount
    
    else:
        discount = 0.50 * ticket_price
        ticket_price -= discount

else:
    print ('You are over 18')
    if age > 65:
        discount = 0.10 * ticket_price
        ticket_price -= discount

print ('Your age: ', age)
print ('Ticket price: ', ticket_price)