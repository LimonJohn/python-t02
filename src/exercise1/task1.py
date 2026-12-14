import asyncio
import aiohttp
import aiofiles
import os
from aioconsole import ainput
from prettytable import PrettyTable

def draw_tables(info):
    table_downloads = PrettyTable()
    table_downloads.field_names = ["Ссылка", "Статус"]
    table_downloads.align["Ссылка"] = "l" 
        
    for url, status in info:
        table_downloads.add_row([url, status])

    return table_downloads

async def path_handler(path):
    if not path:
        return False
    try:
        os.makedirs(path, exist_ok=True)
        test_file = os.path.join(path, '.test_write_permission')
        async with aiofiles.open(test_file, 'w') as f:
            await f.write('test')
        os.remove(test_file)
        return True
    except (PermissionError, OSError):
        return False
    
async def download_image(session, url, path):
    try:
        # Кастомный таймаут, чтобы задача не висела 5 минут
        async with session.get(url, timeout=5) as response: 
            if response.status == 200:
                # Извлекаем имя файла
                filename = os.path.join(path, url.split('/')[-1])
                async with aiofiles.open(filename, mode='wb') as file:
                    async for chunk in response.content.iter_chunked(64 * 1024):
                        await file.write(chunk)
                return (url, "Успех")
            else:
                return (url, "Ошибка")
    except Exception:
        # Перехватываем любые ошибки сети (недоступный хост, таймаут и т.д.)
        return (url, "Ошибка")

async def main():
    # Обработка пути
    while True:
        save_path = (await ainput("Введите путь: ")).strip()
        if await path_handler(save_path):
            break
        print("Некорректный путь или нет доступа. Попробуйте другой путь.")

    print("Введите ссылки на изображения (пустая строка, чтобы завершить ввод):")
    image_tasks = []

    # Создаем одну сессию для всех загрузок
    async with aiohttp.ClientSession() as session:
        # Асинхронный ввод
        while True:
            url = (await ainput()).strip()
            if not url:
                break
            # Запускаем загрузку сразу же, не дожидаясь ввода следующих ссылок
            task = asyncio.create_task(download_image(session, url, save_path))
            image_tasks.append(task)

        # Проверка статуса задач после окончания ввода
        if image_tasks:
            pending_tasks = [task for task in image_tasks if not task.done()]
            if pending_tasks:
                print("Ожидаем завершения загрузки изображений...")
            
            # Ждем завершения всех задач и собираем результаты
            results = await asyncio.gather(*image_tasks)
            print(draw_tables(results))
        else:
            print("Ссылки не были введены.")
    
if __name__ == '__main__':
    asyncio.run(main())