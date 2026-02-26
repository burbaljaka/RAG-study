"""
Локальная транскрипция .webm: речь → текст (русский).

Принципы (как в фазе 1): всё локально, без API-ключей, один скрипт.
Использует faster-whisper (CTranslate2) — модель Whisper запускается на твоём компьютере.

Перед запуском:
  - ffmpeg установлен (brew install ffmpeg)
  - pip install -r requirements.txt
  - Первый запуск скачает модель с Hugging Face (один раз).

   python transcribe.py "/Users/timurkapitonov/Downloads/INT 2026.02.25 10-00. SRM Dev. Ежедневный митинг.webm" -o transcript.txt -l ru
"""
import os.path
from pathlib import Path
import argparse
import sys

from langchain_ollama import ChatOllama


def transcribe(
    input_path: str | Path,
    *,
    output_path: str | Path | None = None,
    language: str = "ru",
    model_size: str = "base",
    device: str = "auto",
    compute_type: str = "int8",
) -> str:
    """
    Транскрибирует аудио/видео файл (в т.ч. .webm) в текст.

    Args:
        input_path: путь к .webm или другому аудио/видео.
        output_path: куда записать текст (если None — только возвращаем строку).
        language: код языка (ru для русского).
        model_size: размер модели Whisper: tiny, base, small, medium, large-v3.
        device: "cuda", "cpu" или "auto".
        compute_type: int8 (экономия памяти), float16 и т.д.

    Returns:
        Текст транскрипции.
    """
    input_path = Path(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Файл не найден: {input_path}")

    # Ленивый импорт: тяжёлая модель грузится только при вызове
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device=device, compute_type=compute_type)
    segments, info = model.transcribe(str(input_path), language=language, beam_size=1)
    text_parts = [s.text.strip() for s in segments if s.text.strip()]
    result = "\n".join(text_parts).strip()

    if output_path is not None:
        Path(output_path).write_text(result, encoding="utf-8")

    return result


def create_meeting_minutes(transcirbed: str):
    """
    Создаёт текстовые заметки на основе транскрипции.
    """
    MODEL = "qwen2.5:7b"
    llm = ChatOllama(model=MODEL, temperature=0.3)
    quest = f"составь пожалуйста резюме созвона, обрати внимание на вопрос по статусу отсутствия и про работу с файлами: {transcirbed}"
    return llm.invoke(quest).content


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Локальная транскрипция .webm (и др.) в текст на русском."
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Путь к .webm или другому аудио/видео файлу",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Файл для сохранения транскрипции (по умолчанию — в консоль)",
    )
    parser.add_argument(
        "-l",
        "--language",
        default="ru",
        help="Код языка (по умолчанию: ru)",
    )
    parser.add_argument(
        "-m",
        "--model",
        default="base",
        choices=["tiny", "base", "small", "medium", "large-v3"],
        help="Размер модели Whisper (base — баланс скорость/качество)",
    )
    parser.add_argument(
        "--device",
        default="auto",
        choices=["auto", "cpu", "cuda"],
        help="Устройство: auto, cpu или cuda",
    )
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Ошибка: файл не найден — {args.input}", file=sys.stderr)
        sys.exit(1)
    if not os.path.exists(args.output):
        print("File not found")

        try:
            text = transcribe(
                args.input,
                output_path=args.output,
                language=args.language,
                model_size=args.model,
                device=args.device,
            )
        except Exception as e:
            print(f"Ошибка транскрипции: {e}", file=sys.stderr)
            sys.exit(1)

        if args.output is None:
            print(text)
        else:
            print(f"Транскрипция записана в {args.output}", file=sys.stderr)
    else:
        text = Path(args.output).read_text(encoding="utf-8")
        print("File found, skipping transcription:", file=sys.stderr)
    final = create_meeting_minutes(text)
    print(final)


if __name__ == "__main__":
    main()
