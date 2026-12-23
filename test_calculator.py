from app.tools.calculator import calculator

result = calculator.invoke({
    "expression": "1250 * 48"
})

print(result)