"""
Desplegament del model

Ara que ja hem aconseguit fer el nostre model persistent, crearem un petit
servidor, emprant el framework Flask, per a construir un servei que ens permeti
realitzar prediccions mitjançant peticions web.

Abans de res, afegirem la dependència al projecte (des de la consola):

conda install anaconda::flask
Una vegada instal·lada, ens dirigirem al directori cas_practic i crearem un nou
script de Python anomenat churn_predict_service.py amb una funció que ens
permetrà realitzar prediccions sobre el model:

"""


def predict_single(customer, dv, model):
    x = dv.transform([customer])
    y_pred = model.predict_proba(x)[:, 1]
    return (y_pred[0] >= 0.5, y_pred[0])


"""
Aquest mètode ens retornarà una tupla. El primer element de la tupla indicarà
si el client especificat es donarà de baixa dels serveis, mentre que el segon
element de la tupla ens dona la probabilitat de fer-ho.

A continuació, crearem un script anomenat churn_predict_app.py, també en el
directori cas_practic del projecte. Aquest script inicialitzarà el servidor de
Flask i exposarà un endpoint que podrem consumir per a realitzar les prediccions
sobre el model utilitzant el servei anterior:
"""
