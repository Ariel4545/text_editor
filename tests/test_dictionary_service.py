from unittest.mock import Mock

from services.dictionary_service import DictionaryClient


def test_lookup_formats_dictionary_data_and_reuses_response(monkeypatch):
    response = Mock(status_code=200)
    response.json.return_value = [{
        'meanings': [{
            'partOfSpeech': 'noun',
            'synonyms': ['greeting'],
            'antonyms': [],
            'definitions': [{
                'definition': 'A greeting.',
                'synonyms': ['welcome'],
                'antonyms': ['farewell'],
            }],
        }],
    }]
    get = Mock(return_value=response)
    monkeypatch.setattr('services.dictionary_service.requests.get', get)
    client = DictionaryClient()

    assert client.meaning('hello there') == {'noun': ['A greeting.']}
    assert client.synonym('hello there') == ['greeting', 'welcome']
    assert client.antonym('hello there') == ['farewell']
    get.assert_called_once_with(
        'https://api.dictionaryapi.dev/api/v2/entries/en/hello%20there', timeout=8.0,
    )


def test_unknown_word_returns_empty_results(monkeypatch):
    response = Mock(status_code=404)
    monkeypatch.setattr('services.dictionary_service.requests.get', Mock(return_value=response))
    client = DictionaryClient()
    assert client.meaning('unknown') == {}
    assert client.synonym('unknown') == []
    assert client.antonym('unknown') == []
    response.json.assert_not_called()
