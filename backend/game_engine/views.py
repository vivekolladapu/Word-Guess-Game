import random
import math
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import GuessGame
from .utils import get_masked_word
from .serializers import GuessInputSerializer

WORDS = ["Hangman", "Python", "Audacix", "Bottle", "Pen"]


@api_view(['POST'])
def new_game(request):
    word = random.choice(WORDS)

    game = GuessGame.objects.create(
        word=word,
        max_incorrect_guesses=math.ceil(len(word) / 2)
    )

    return Response({"game_id": game.id})


@api_view(['GET'])
def game_state(request, id):
    game = get_object_or_404(GuessGame, id=id)

    masked_word = get_masked_word(game.word, game.guessed_letters)

    return Response({
        "status": game.status,
        "word": masked_word,
        "incorrect_guesses": game.incorrect_guesses,
        "remaining_guesses": game.max_incorrect_guesses - game.incorrect_guesses
    })


@api_view(['POST'])
def guess_letter(request, id):
    game = get_object_or_404(GuessGame, id=id)

    serializer = GuessInputSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    letter = serializer.validated_data["letter"]

    # prevent guessing after game ends
    if game.status != "InProgress":
        return Response({"error": "Game already finished"}, status=400)

    # prevent duplicate guesses
    if letter in game.guessed_letters:
        return Response({"error": "Letter already guessed"}, status=400)

    # store guessed letter
    game.guessed_letters.append(letter)

    # increase incorrect guesses
    if letter not in game.word.lower():
        game.incorrect_guesses += 1
        correct = False
    else:
        correct = True

    masked_word = get_masked_word(game.word, game.guessed_letters)

    # determine game status
    if "_" not in masked_word:
        game.status = "Won"
    elif game.incorrect_guesses >= game.max_incorrect_guesses:
        game.status = "Lost"

    # reveal word if lost
    if game.status == "Lost":
        display_word = game.word
    else:
        display_word = masked_word

    game.save()

    return Response({
        "correct": correct,  
        "status": game.status,
        "word": display_word,
        "incorrect_guesses": game.incorrect_guesses,
        "remaining_guesses": game.max_incorrect_guesses - game.incorrect_guesses
    })