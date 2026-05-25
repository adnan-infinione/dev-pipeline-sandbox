"""Small math helpers."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def modulo(a, b):
    if b == 0:
        raise ValueError("modulo by zero")
    return a % b
