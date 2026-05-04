from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Decision
from django.contrib.auth.models import User
from .models import Option , Decision , Factor , Score

@api_view(['POST'])
def create_decision(request):
    user = User.objects.first()
    title = request.data.get('title')

    decision = Decision.objects.create(
        user = user,
        title = title
    )

    return Response({
        "id" : decision.id ,
        "title" : decision.title
    })

@api_view(['POST'])
def add_option(request):
    decision_id = request.data.get('decision_id')
    name = request.data.get('name')

    decision = Decision.objects.get(id=decision_id)

    option = Option.objects.create(
        decision = decision,
        name = name
    )

    return Response({
        "id" : option.id,
        "name" : option.name
    })


@api_view(['POST'])
def add_factor(request):
    decision_id = request.data.get('decision_id')
    name = request.data.get('name')
    weight = request.data.get('weight')

    decision = Decision.objects.get(id=decision_id)


    factor  = Factor.objects.create(
        decision = decision,
        name = name ,
        weight = weight
    )

    return Response({
        "id" : factor.id,
        "name" : factor.name ,
        "weight" : factor.weight
    })

from .models import Score

@api_view(['POST'])
def add_score(request):
    option_id = request.data.get('option_id')
    factor_id = request.data.get('factor_id')
    value = request.data.get('value')


    option = Option.objects.get(id=option_id)
    factor = Factor.objects.get(id=factor_id)

    score = Score.objects.create(
        option = option , 
        factor = factor,
        value = value
    )

    return Response({
        "id" : score.id,
        "value" : score.value
    })

@api_view(['GET'])

def get_result(request, decision_id):

    options = Option.objects.filter(decision_id = decision_id)

    result = {}

    for option in options : 
        total  = 0 
        scores = Score.objects.filter(option = option)

        for s in scores : 

            total += s.value * s.factor.weight

        result[option.name] = total 
    
    return Response(result)