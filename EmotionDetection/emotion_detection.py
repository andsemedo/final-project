
import requests, json


def emotion_detector(text_to_analyze):
    """Analyze the emotions expressed in the provided text."""

    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    payload = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers
    )

    result_dict = convert_response_text_to_dict(response.text)
    
    emotions_dict = get_emotions_dict(result_dict)

    dominant_emotion = find_dominant_emotion(emotions_dict)

    return format_response_json(emotions_dict, dominant_emotion)


def convert_response_text_to_dict(text):
    return json.loads(text)

def get_emotions_dict(emotions):
    return emotions["emotionPredictions"][0]["emotion"]

def find_dominant_emotion(emotions):
    return max(emotions, key=emotions.get)

def format_response_json(emotions, dominant_emotion):
    return {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
        "dominant_emotion": dominant_emotion
    }