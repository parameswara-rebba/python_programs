# Lesson: Else and finally
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/03_else_and_finally.py

"""try can also have else (runs only if NO error happened) and finally (ALWAYS runs)."""


def read_number(text):
    print(f"read_number({text!r})")
    try:
        value = float(text)
    except ValueError:
        print("  except: not a number")
        return None
    else:
        print("  else: converted fine")    # keep the try block small; put follow-up code here
        return value
    finally:
        print("  finally: always runs (even after return)")


read_number("3.5")
read_number("abc")

# finally is used for clean-up that must happen no matter what
connection_open = True
try:
    print("working with the connection...")
    raise RuntimeError("something broke")
except RuntimeError as e:
    print("handled:", e)
finally:
    connection_open = False
    print("connection closed:", not connection_open)
