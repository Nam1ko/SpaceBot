import requests
import random

NASA_APOD_URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

def get_apod(date=None):
    if date:
        date_code = date[2:4] + date[5:7] + date[8:10]
        url = f"{NASA_APOD_URL}/{date_code}"
    else:
        url = NASA_APOD_URL

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        if isinstance(data, list):
            if not data:
                raise Exception("NASA не вернуло данные для этой даты.")
            data = data[0]

        return data

    except requests.exceptions.Timeout:
        raise Exception("Превышено время ожидания ответа NASA.")

    except requests.exceptions.ConnectionError:
        raise Exception("Не удалось подключиться к NASA API.")

    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 404:
            raise Exception("Для этой даты фотография NASA не найдена.")

        raise Exception(
            f"NASA API вернул ошибку: HTTP {error.response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise Exception("Произошла ошибка при запросе к NASA API.")

def get_mars_photo(rover="curiosity"):
    available_rovers = [
        "curiosity",
        "perseverance",
        "opportunity",
        "spirit"
    ]

    rover = rover.lower()

    if rover not in available_rovers:
        raise Exception("Неизвестный марсоход.")

    params = {
        "q": f"Mars {rover} rover",
        "media_type": "image",
        "page_size": 30
    }

    try:
        response = requests.get(
            "https://images-api.nasa.gov/search",
            params=params,
            timeout=30
        )
        response.raise_for_status()

        data = response.json()
        items = data.get("collection", {}).get("items", [])

        if not items:
            raise Exception("Фотографии этого марсохода не найдены.")

        photo = random.choice(items)
        metadata = photo.get("data", [{}])[0]
        links = photo.get("links", [])

        if not links:
            raise Exception("У фотографии отсутствует ссылка.")

        return {
            "title": metadata.get("title", "Фотография Марса"),
            "description": metadata.get("description", ""),
            "date": metadata.get("date_created", ""),
            "image_url": links[0].get("href", "")
        }

    except requests.exceptions.Timeout:
        raise Exception("Превышено время ожидания ответа NASA.")

    except requests.exceptions.ConnectionError:
        raise Exception("Не удалось подключиться к NASA.")

    except requests.exceptions.HTTPError as error:
        raise Exception(
            f"NASA API вернул ошибку: HTTP {error.response.status_code}"
        )

    except requests.exceptions.RequestException:
        raise Exception("Произошла ошибка при запросе к NASA.")
