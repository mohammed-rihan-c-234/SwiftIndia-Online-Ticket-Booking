from django.shortcuts import render, redirect
from datetime import datetime
import random
from .utils import LOCATIONS, generate_routes

def index(request):
    """
    Handles the initial search and passenger data collection.
    """
    if request.method == 'POST':
        # Retrieve lists of passenger names and ages from the dynamic form
        names = request.POST.getlist('p_names')
        ages = request.POST.getlist('p_ages')
        
        # Zip them together into a list of traveler objects for easy iteration in templates
        travelers = [{'name': n, 'age': a} for n, a in zip(names, ages)]
        
        request.session['booking_query'] = {
            'travelers': travelers,
            'from': request.POST.get('from'),
            'to': request.POST.get('to'),
            'date': request.POST.get('date'),
            'passengers': int(request.POST.get('passengers', 1)),
            'preferred': request.POST.get('preferred', 'all')
        }
        return redirect('selection')
    
    return render(request, 'index.html', {
        'locations': LOCATIONS,
        'today': datetime.now().strftime('%Y-%m-%d')
    })

def selection(request):
    """
    Displays available routes based on search criteria.
    """
    query = request.session.get('booking_query')
    if not query:
        return redirect('index')
    
    all_routes = generate_routes(query['from'], query['to'])
    preferred = query.get('preferred', 'all')
    
    # Filter routes if the user selected a specific transport mode
    if preferred != 'all':
        routes = [r for r in all_routes if r['type'] == preferred]
    else:
        routes = all_routes
        
    return render(request, 'selection.html', {
        'query': query,
        'routes': routes
    })

def payment(request):
    """
    Handles the checkout process, pricing calculations, and final booking storage.
    """
    query = request.session.get('booking_query')
    uid = request.GET.get('uid')
    
    if not query or not uid:
        return redirect('index')
    
    # Re-generate routes to identify the specific ticket the user clicked
    routes = generate_routes(query['from'], query['to'])
    selected = next((r for r in routes if r['uid'] == uid), None)
    
    if not selected:
        return redirect('selection')
    
    if request.method == 'POST':
        # Generate a unique PNR and create the final booking record
        pnr = f"IN-{random.randint(100000, 999999)}"
        booking_final = {
            'pnr': pnr,
            'timestamp': datetime.now().strftime('%d %b %Y, %H:%M'),
            'payment_method': request.POST.get('method', 'UPI'),
            **query,    # Includes the 'travelers' list
            **selected  # Includes route details like dep_time, icon, price, etc.
        }
        
        # Save to session history (prepend so new bookings appear at the top)
        history_list = request.session.get('history', [])
        history_list.insert(0, booking_final)
        request.session['history'] = history_list
        request.session['last_pnr'] = pnr
        
        return redirect('success')

    # Pricing logic: Base Price * Passengers + Convenience Fee + 18% GST
    base_total = selected['price'] * query['passengers']
    tax = round(base_total * 0.18)
    convenience_fee = 320
    grand_total = base_total + tax + convenience_fee
    
    return render(request, 'payment.html', {
        'query': query,
        'selected': selected,
        'tax': tax,
        'total': grand_total
    })

def success(request):
    """
    Displays the confirmation ticket (Digital Boarding Pass).
    """
    last_pnr = request.session.get('last_pnr')
    history_list = request.session.get('history', [])
    booking = next((b for b in history_list if b['pnr'] == last_pnr), None)
    
    if not booking:
        return redirect('index')
        
    return render(request, 'success.html', {'booking': booking})

def history(request):
    """
    Displays the travel logs (Passbook).
    """
    return render(request, 'history.html', {
        'history': request.session.get('history', [])
    })

def clear_history(request):
    """
    Deletes all booking logs from the current session.
    """
    if request.method == 'POST':
        if 'history' in request.session:
            del request.session['history']
            request.session.modified = True
    return redirect('history')