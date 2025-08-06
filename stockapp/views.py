# from django.shortcuts import render
# import yfinance as yf

# def index(request):
#     price = None
#     symbol = ''
#     if request.method == 'POST':
#         symbol = request.POST.get('symbol')
#         if symbol:
#             data = yf.Ticker(symbol)
#             price = data.info.get('regularMarketPrice', 'Not available')
#     return render(request, 'index.html', {'price': price, 'symbol': symbol})



# views.py
from django.shortcuts import render
from django.http import JsonResponse
import yfinance as yf

def index(request):
    return render(request, 'stock_visualizer.html')

def get_stock_data(request):
    symbol = request.GET.get('symbol')
    stock = yf.Ticker(symbol)
    data = stock.history(period="1mo")
    return JsonResponse(data.to_dict())