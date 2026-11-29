"""Dictionary lookups without PyDictionary's Python 2-only dependencies."""

from urllib.parse import quote

import requests


class DictionaryClient:
    def __init__(self, timeout: float = 8.0):
        self.timeout = timeout
        self._term = None
        self._entries = []

    def _lookup(self, term: str):
        if term != self._term:
            response = requests.get(
                f'https://api.dictionaryapi.dev/api/v2/entries/en/{quote(term, safe="")}',
                timeout=self.timeout,
            )
            if response.status_code == 404:
                entries = []
            else:
                response.raise_for_status()
                entries = response.json()
                if not isinstance(entries, list):
                    raise ValueError('Unexpected dictionary response')
            self._entries = entries
            self._term = term
        return self._entries

    def meaning(self, term: str):
        meanings = {}
        for entry in self._lookup(term):
            for meaning in entry.get('meanings', []):
                definitions = meanings.setdefault(meaning.get('partOfSpeech', 'other'), [])
                definitions.extend(
                    item['definition'] for item in meaning.get('definitions', [])
                    if item.get('definition')
                )
        return meanings

    def _related(self, term: str, kind: str):
        words = set()
        for entry in self._lookup(term):
            for meaning in entry.get('meanings', []):
                words.update(meaning.get(kind, []))
                for definition in meaning.get('definitions', []):
                    words.update(definition.get(kind, []))
        return sorted(words, key=str.casefold)

    def synonym(self, term: str):
        return self._related(term, 'synonyms')

    def antonym(self, term: str):
        return self._related(term, 'antonyms')
