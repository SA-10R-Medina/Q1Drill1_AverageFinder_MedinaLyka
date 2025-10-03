from pyscript import document

def compute_average(event):
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)

    average = (score1 + score2) / 2

    if average >= 75:
        result = "Yes"
        color = "green"
    else:
        result = "No"
        color = "red"

    document.getElementById("average").innerText = str(round(average, 2))
    result_span = document.getElementById("result")
    result_span.innerText = result
    result_span.style.color = color
