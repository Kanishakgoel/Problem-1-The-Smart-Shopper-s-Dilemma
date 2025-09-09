from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def search_products(request):
    query = request.GET.get('query', '').strip()
    
    if not query:
        return Response({'error': 'Query parameter is required'})
    
    # Mock response for testing
    results = [
        {
            'name': f'Test Product for {query}',
            'brand': 'Test Brand',
            'price': 9.99,
            'currency': 'USD',
            'weight': '500g',
            'source': 'Mock Data'
        }
    ]
    
    return Response({
        'query': query,
        'results': results,
        'source': 'mock',
        'response_time': 0.1
    })