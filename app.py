from flask import Flask, render_template, request
import random
app = Flask(__name__)

# Palabras clave y respuestas mejoradas
respuestas = {
    "hola": [
        "Hola! Estoy aqui para ayudarte con tus preguntas sobre reciclaje",
        "Hola! En que puedo ayudarte sobre el reciclaje"
    ],
    "reciclaje | definición":[
        "El reciclaje es el proceso de convertir materiales desechados en nuevos productos, reduciendo la necesidad de extraer y procesar materias primas.",
        "El reciclaje consiste en recolectar materiales desechados, procesarlos adecuadamente para darles nueva vida y utilizarlos nuevamente en la fabricación de productos nuevos."
    ],
        "importancia | reciclar": [
        "El reciclaje ayuda a conservar los recursos naturales, como el agua, la energía y las materias primas, al reducir la necesidad de extraer y procesar materias primas vírgenes (EPA, 2022).",
        "El reciclaje reduce la cantidad de residuos que se envían a los vertederos, lo que a su vez reduce la contaminación del suelo, el aire y el agua (EPA, 2022).",
        "El reciclaje reduce la cantidad de energía necesaria para producir nuevos productos, lo que a su vez reduce las emisiones de gases de efecto invernadero (EPA, 2022).",
        "El reciclaje es un componente clave de la economía circular, que busca reducir el desperdicio y promover el uso eficiente de los recursos (EPA, 2022)."
    ],
        "tipos | materiales | reciclar": [
        "Según la Agencia de Protección Ambiental de los Estados Unidos (EPA), los materiales comunes reciclables incluyen papel, cartón, plástico, vidrio y metal. Ejemplos comunes son periódicos, botellas de vidrio, latas de aluminio, entre otros.",
        "Los materiales comunes que se pueden reciclar incluyen papel y cartón (como periódicos y cajas), plásticos (botellas de agua y envases de comida), vidrio (botellas y frascos), y metales (latas de aluminio y acero).",
        "Algunos materiales reciclables comunes son papel, cartón, plástico, vidrio y metal. Estos incluyen desde periódicos hasta botellas de vidrio y latas de metal.",
        "Además de materiales comunes como papel, plástico, vidrio y metal, también se pueden reciclar dispositivos electrónicos, madera y materiales de construcción, y algunos tipos de baterías y textiles."
    ],
        "electronicos | reciclables": [
        "Los materiales electrónicos reciclables incluyen computadoras, teléfonos móviles, televisores, monitores, altavoces y reproductores de CD.",
        "Dispositivos electrónicos como computadoras, teléfonos móviles, tabletas, televisores y equipos de audio, como altavoces y reproductores, son reciclables.",
        "Se pueden reciclar dispositivos electrónicos tales como computadoras, teléfonos móviles, televisores y monitores, así como equipos de sonido y audio como reproductores y altavoces."
    ],
        "jardinería | construcción": [
        "Los materiales reciclables de jardinería incluyen hojas, ramas y flores. También se pueden reciclar materiales de construcción como madera, yeso y cemento, así como piedras y rocas.",
        "En jardinería, los materiales reciclables incluyen hojas, ramas, y flores. Para la construcción, materiales como madera, cemento y piedra también son reciclables.",
        "Los materiales reciclables en jardinería son hojas, ramas y flores, mientras que en construcción incluyen madera, cemento, yeso, piedras y rocas."
    ],
        "otros materiales ": [
        "Otros materiales reciclables incluyen baterías, lámparas y luces (como las lámparas fluorescentes y LED), así como materiales textiles como ropa, telas y alfombras.",
        "Materiales como baterías (de níquel-cadmio o plomo-ácido), lámparas (fluorescentes y LED), y textiles (ropa, telas y alfombras) también se pueden reciclar.",
        "Además de los materiales comunes, también se pueden reciclar baterías, lámparas y luces, y materiales textiles como ropa, alfombras y telas."
    ],
        "Papel | cartón": [
        "Recolección: Se recogen los papeles y cartones en contenedores designados.",
        "Separación: Se separan los papeles y cartones por tipo (papel, cartón, papel de oficina, etc.).",
        "Limpieza: Se limpian para eliminar impurezas y grasa.",
        "Desmenuzación: Se desmenuzan en fibras.",
        "Pelletización: Se convierten en pellets para su transporte.",
        "Producción de papel nuevo: Se utilizan los pellets para producir papel nuevo."
    ],
        "Plástico": [
        "Recolección: Se recogen los plásticos en contenedores designados.",
        "Separación: Se separan los plásticos por tipo (PET, HDPE, PVC, etc.).",
        "Limpieza: Se limpian para eliminar impurezas y grasa.",
        "Desmenuzación: Se desmenuzan en pequeñas piezas.",
        "Pelletización: Se convierten en pellets para su transporte.",
        "Producción de productos plásticos: Se utilizan los pellets para producir nuevos productos plásticos."
    ],
       "Vidrio": [
        "Recolección: Se recogen los vidrios en contenedores designados.",
        "Separación: Se separan los vidrios por tipo (vidrio transparente, vidrio color, etc.).",
        "Limpieza: Se limpian para eliminar impurezas y grasa.",
        "Desmenuzación: Se desmenuzan en pequeñas piezas.",
        "Fundición: Se funden para producir vidrio moldeado.",
        "Producción de productos de vidrio: Se utilizan los vidrios fundidos para producir nuevos productos de vidrio."
    ],
        "Metal": [
        "Recolección: Se recogen los metales en contenedores designados.",
        "Separación: Se separan los metales por tipo (aluminio, acero, cobre, etc.).",
        "Limpieza: Se limpian para eliminar impurezas y grasa.",
        "Fundición: Se funden para producir lingotes.",
        "Producción de productos metálicos: Se utilizan los lingotes para producir nuevos productos metálicos."
    ],
        "reciclaje | ayuda | medio ambiente": [
        "Reciclar ayuda al medio ambiente ya que es una forma de combatir la contaminación de los suelos y mares, puesto que la presencia prolongada de basura en ellos acarrea cambios impredecibles en sus procesos bióticos y ecológicos.",
        "El reciclaje reduce la cantidad de residuos que se envían a los vertederos, lo que ayuda a disminuir la contaminación del aire y del suelo, además de conservar los recursos naturales y reducir la necesidad de producir nuevos materiales."
    ],
        "procesos | reciclar | pasos": [
        "Trituración: Se trituran los materiales para reducir su tamaño.",
        "Limpieza: Se limpian para eliminar impurezas y grasa.",
        "Separación: Se separan los materiales por tipo.",
        "Transporte: Se transportan a plantas de reciclaje.",
        "Fundición: En algunos casos, los materiales reciclados se funden para crear nuevos productos."
    ],
        "impacto | reciclaje | medio ambiente": [
        "Reduce la extracción de recursos naturales.",
        "Disminuye la contaminación del aire y del agua.",
        "Conserva la energía y el agua.",
        "Reduce la producción de gases de efecto invernadero.",
        "Protege la biodiversidad y los ecosistemas."
    ],
        "tipos | reciclaje | existen": [
        "Existen tres tipos de reciclaje principales: el reciclaje primario, o de circuito cerrado, convierte los materiales en más de lo mismo, como papel en más papel o las latas de refresco en más latas de refresco.",
        "El reciclaje secundario transforma un producto desechado en otros objetos fabricados con el mismo material.",
        "El reciclaje terciario o químico descompone químicamente los materiales para producir con ellos algo muy diferente."
    ],
        "reciclaje | economía | beneficios": [
        "El reciclaje ayuda en la economía ya que conlleva varios beneficios, entre estos el ahorro de materias primas, energía, agua y reducir las emisiones de gases de efecto invernadero.",
        "Reciclar y reusar, ayuda al planeta, pero también a las personas, ya que fomenta la creación de empleo en el sector del reciclaje y reduce la dependencia de materiales nuevos."
    ],
        "reciclaje | pet | definición": [
        "El reciclaje PET es para productos que corresponden al Polietilentereftalato (polímero). Actualmente existen dos tipos de reciclaje de PET, el reciclaje químico y el mecánico.",
        "El PET es un plástico ampliamente utilizado en envases y botellas. El reciclaje de PET permite reutilizar este material a través de procesos mecánicos y químicos, reduciendo la necesidad de producir nuevo plástico y ayudando a conservar recursos naturales."
    ],
        "reutilizar | casa": [
        "Donar objetos en buen estado a organizaciones benéficas o a amigos y familiares.",
        "Reutilizar envases y recipientes para almacenar otros objetos.",
        "Transformar objetos viejos en objetos nuevos, como convertir una vieja camiseta en una bolsa.",
        "Comprar productos de segunda mano en lugar de nuevos."
    ],
        "clasificar | basura": [
        "Separa los materiales orgánicos (comida, restos de jardín) de los inorgánicos (plástico, papel, vidrio).",
        "Separa los materiales reciclables (plástico, papel, vidrio) de aquellos que no lo son.",
        "Utiliza contenedores separados para cada tipo de material."
    ],
        "restos | comida | clasificar": [
        "Compostaje: Puedes crear un compost en tu hogar para convertir las sobras de comida en un fertilizante natural para tus plantas.",
        "Eliminación responsable: Si no puedes donar o reciclar las sobras de comida, asegúrate de eliminarlas de manera responsable, utilizando bolsas biodegradables y evitando tirarlas en la calle o en espacios públicos."
    ],
        "tirar | aceite | cocina": [
        "El aceite de cocina se puede reutilizar o desechar de manera responsable. Puede reutilizarse solo en ciertos casos donde aún es reciente; se puede filtrar el aceite usado a través de un paño limpio o papel toalla para eliminar los residuos sólidos o reutilizarlo para freír, siempre y cuando el aceite siga siendo claro y no tenga un olor desagradable.",
        "No se debe verter en el drenaje ya que puede obstruir las tuberías y dañar el sistema de alcantarillado. Puedes colocar el aceite usado en recipientes adecuados, como botellas o contenedores de plástico con tapa. Si tienes la oportunidad, se puede llevar a centros de reciclaje."
    ],
        "tirar | detergentes": [
        "No verter detergentes líquidos en el drenaje.",
        "Diluir detergentes líquidos con agua antes de botarlos.",
        "Botar detergentes en polvo y envases vacíos en la basura común.",
        "Leer las etiquetas de productos de limpieza para seguir instrucciones de eliminación específicas.",
        "No mezclar productos de limpieza con otros productos químicos.",
        "Reducir el uso de productos químicos y optar por productos ecológicos."
    ],
        "tirar | heces | mascotas": [
        "La eliminación adecuada de las heces de las mascotas es importante para mantener la higiene y prevenir la propagación de enfermedades. Utiliza bolsas biodegradables para recoger las heces de tus mascotas. Estas bolsas se descomponen rápidamente y no dañan el medio ambiente, y se pueden tirar en los contenedores de basura de tu hogar, siempre y cuando estén envueltas en las bolsas.",
        "En algunos casos, algunas ciudades y municipios tienen puntos de recolección de residuos especiales para mascotas, donde puedes desechar las heces de manera segura y ecológica."
    ],
        "hacer | compostaje | propio": [
        "El compostaje es un proceso natural que convierte los residuos orgánicos en un fertilizante rico en nutrientes para tus plantas. Puedes comprar un recipiente especialmente diseñado para compostaje o construir una caja de madera, dejando espacio entre las maderas para que circule el aire. Alterna capas de desechos de comida y del jardín con capas de tierra, mantenlo húmedo y revuelvelo cada una o tres semanas.",
        "Cuanto más pequeñas sean las piezas de comida y los desechos, más rápido se descompondrán. El proceso de descomposición se hace más lento en invierno, pero puedes seguir agregando materia orgánica. Los materiales ideales para el compostaje incluyen cáscaras de huevo, restos de verduras y frutas, follaje, tallos frescos, hojas secas y abonos verdes."
    ],
        "disminuir | bolsas | plástico": [
        "Utiliza bolsas reutilizables de tela, algodón o poliéster para hacer tus compras.",
        "Opta por bolsas de papel en lugar de plástico para envolver tus compras.",
        "Utiliza cestas o canastas para llevar tus compras en lugar de bolsas de plástico."
    ],
        "cascaras | huevo | compostar": [
        "Las cáscaras de huevo pueden ser reutilizadas de varias maneras, principalmente en jardines. Funcionan como fertilizante natural y repelente de plagas. Simplemente tritura las cáscaras y mezclalas con la tierra.",
        "Puedes utilizar las cáscaras de huevo trituradas como fertilizante para tus plantas. Además, las cáscaras también pueden ayudar a repeler plagas como los caracoles y las babosas en el jardín."
    ],
        "reciclar | ropa | telas": [
        "Dona la ropa y las telas que estén en buen estado a organizaciones benéficas, tiendas de segunda mano o a amigos y familiares que puedan aprovecharlas.",
        "Algunas tiendas y empresas ofrecen programas de reciclaje de telas. Puedes llevar tus telas viejas a estos lugares y recibir un descuento o un incentivo por participar en el programa.",
        "Puedes transformar tus telas viejas en nuevos productos, como bolsas, fundas, cojines, etc."
    ],
        "tirar | plantas | hojas secas": [
        "Puedes depositar las plantas o hojas secas en contenedores de residuos orgánicos.",
        "Algunas ciudades y municipios tienen puntos de recolección de residuos verdes, donde se pueden depositar plantas secas y otros materiales orgánicos.",
        "Si tienes un jardín o un espacio al aire libre, puedes crear un jardín de compostaje para descomponer las plantas secas y otros materiales orgánicos."
    ],
        "empezar | reciclaje": [
        "Para empezar en el reciclaje, investiga sobre el reciclaje en tu área: Averigua qué materiales se pueden reciclar en tu comunidad y dónde se pueden depositar. Separa los materiales reciclables y utiliza contenedores adecuados.",
        "Un buen comienzo es educarte sobre qué materiales son reciclables y cómo deben ser tratados. Una vez que tengas esa información, comienza separando los materiales reciclables en tu hogar y asegurándote de llevarlos a los puntos de recolección designados."
    ],
        "tirar | sartenes | recipientes | rotos": [
        "Los sartenes o recipientes que se quieran desechar deben de tirarse en contenedores de residuos metálicos. También puedes buscar centros de reciclaje, donde generalmente aceptan este tipo de materiales.",
        "Si el sartén o recipiente está en buen estado, considera venderlo o donarlo en tiendas de segunda mano. Si ya no es útil, asegúrate de llevarlo a un centro de reciclaje especializado en metales."
    ],
        "reciclar | dos veces | material": [
        "Algunos materiales, como el papel y el cartón, pueden ser reciclados varias veces, aunque su calidad puede disminuir con cada ciclo de reciclaje.",
        "La capacidad de reciclar un material varias veces depende de su tipo y de la tecnología disponible. Por ejemplo, materiales como el plástico o el vidrio pueden ser reciclados más veces que otros materiales, pero la calidad del material puede verse afectada."
    ],
        "centros | reciclaje | encontrar": [
        "Algunos centros de reciclaje en Lerma de Villada son: Proambi (reciclaje de equipos tecnológicos y componentes eléctricos y electrónicos), International Disposal Recycling Group S.A de C.V (reciclaje de plástico postconsumo), Green Recycles (reciclaje y transformación de residuos en nuevos productos), y Comercializadora De Cartón y Papel Del Centro S de RL de CV (reciclaje de cartón y papel).",
        "Puedes buscar centros de reciclaje locales como Proambi, que recicla equipos electrónicos, o Green Recycles, que transforma residuos en nuevos productos. Además, existen empresas como International Disposal Recycling Group que reciclan plásticos, y Comercializadora De Cartón y Papel Del Centro que se especializa en cartón y papel."
    ],
        "color | recipientes | significado": [
        "El color azul es para materiales que contienen PET. El color rojo es para materiales que contienen PEAD (polietileno de alta densidad). El color naranja es para materiales que contienen aluminio. El color verde es para materiales que contienen hojalata. El color gris es para materiales que contienen PEBD (polietileno de baja densidad). El color negro es para materiales que contienen BOPP (polietileno biorientado).",
        "Los colores de los recipientes indican el tipo de material: azul para PET, rojo para PEAD, naranja para aluminio, verde para hojalata, gris para PEBD y negro para BOPP. Cada color está destinado a facilitar la clasificación de los materiales reciclables."
    ],
        "que | es | pet": [
        "El polietileno tereftalato (PET) es un tipo de plástico ligero, flexible y transparente. Se puede identificar mediante el código de reciclaje '#1' o por su aspecto transparente y suave al tacto.",
        "El PET (polietileno tereftalato) es un plástico comúnmente utilizado en botellas y envases. Es ligero, flexible y transparente, y se puede identificar con el código de reciclaje '#1' o por su textura suave."
    ],
        "materiales | contienen | pet": [
        "Los materiales que contienen PET incluyen botellas de agua, envases de alimentos y algunas telas sintéticas.",
        "El PET se encuentra comúnmente en productos como botellas de agua, envases de alimentos y también en algunos tipos de ropa fabricada con fibras sintéticas."
    ],
        "que | es | pead": [
        "El polietileno de alta densidad (PEAD) es un tipo de plástico resistente y ligero. Se puede identificar con el código de reciclaje '#2' y generalmente tiene una textura lisa y es opaco.",
        "El PEAD (polietileno de alta densidad) es un plástico duradero y ligero. Se puede identificar visualmente por su apariencia opaca y textura lisa, además de su código de reciclaje '#2'."
    ],
        "materiales | contienen | pead": [
        "Los materiales que contienen PEAD incluyen botellas de leche, botellas de detergente, contenedores de alimentos, tuberías y recipientes para productos químicos.",
        "El PEAD se encuentra en materiales como botellas de leche, botellas de detergente, envases de productos alimenticios, tuberías de agua y recipientes para productos químicos."
    ],
        "que | es | aluminio": [
        "El aluminio es un metal ligero y resistente. Se puede identificar visualmente por su brillo y textura lisa.",
        "El aluminio es un metal de bajo peso y alta resistencia. Es fácil de reconocer por su superficie brillante y su textura suave al tacto."
    ],
        "materiales | contienen | aluminio": [
        "Los materiales que contienen aluminio incluyen latas de bebidas, envases de alimentos, papel de aluminio, utensilios de cocina y componentes de vehículos.",
        "El aluminio se encuentra en materiales como latas de refrescos, envases de alimentos, papel de aluminio, utensilios de cocina y partes de vehículos."
    ],
        "que | es | hojalata": [
        "La hojalata es un tipo de acero recubierto de estaño. Se puede identificar visualmente por su brillo y su textura lisa.",
        "La hojalata es un metal que consiste en acero recubierto con una capa de estaño. Su apariencia es brillante y tiene una textura lisa, lo que permite identificarlo fácilmente."
    ],
        "materiales | contienen | hojalata": [
        "Los materiales que contienen hojalata incluyen latas de alimentos, latas de bebidas, envases de productos químicos y componentes de electrodomésticos.",
        "La hojalata se encuentra en materiales como latas de alimentos, latas de bebidas, envases de productos químicos y partes de electrodomésticos."
    ],
        "que | es | pebd": [
        "El polietileno de baja densidad (PEBD) es un tipo de plástico flexible y ligero. Se puede identificar con el código de reciclaje '#4' y generalmente es transparente con una textura suave.",
        "El PEBD (polietileno de baja densidad) es un plástico ligero y flexible. Se identifica visualmente con el código de reciclaje '#4' y tiene una textura suave y transparente."
    ],
        "materiales | contienen | pebd": [
        "Los materiales que contienen PEBD incluyen bolsas de plástico, envases de alimentos, tuberías y recipientes para productos químicos.",
        "El PEBD se encuentra en materiales como bolsas de plástico, envases de alimentos, tuberías y recipientes para productos químicos."
    ],
        "que | es | bopp": [
        "El polietileno biorientado (BOPP) es un tipo de plástico biodegradable y renovable. Se puede identificar visualmente ya que es transparente y tiene una textura suave.",
        "El BOPP (polietileno biorientado) es un plástico biodegradable y renovable, fácilmente reconocible por su transparencia y su textura suave."
    ],
        "materiales | contienen | bopp": [
        "Los materiales que contienen BOPP incluyen bolsas de plástico biodegradables, envases de alimentos, recipientes para productos químicos y componentes de electrodomésticos.",
        "El BOPP se encuentra en materiales como bolsas de plástico biodegradables, envases de alimentos, recipientes para productos químicos y partes de electrodomésticos."
    ],
        "identificar | envoltura | empaque | color | recipientes | cada": [
        "Para identificar tu envoltura o empaque, compara la textura y la apariencia con la guía de colores: Azul para PET (suave, flexible y transparente), Rojo para PEAD (rígido, opaco y áspero), Naranja para Aluminio (brillo metálico, flexible y delgado), Verde para Hojalata (brillo metálico, rígido y opaco), Gris para PEBD (suave, flexible y opaco), Negro para BOPP (suave, flexible y transparente).",
        "Compara la textura y apariencia de tu envoltura con la guía de colores: Azul para PET (transparente, suave, flexible), Rojo para PEAD (rígido, opaco, áspero), Naranja para Aluminio (brillante, metálico, flexible), Verde para Hojalata (rígido, opaco, metálico), Gris para PEBD (suave, flexible, opaco) y Negro para BOPP (transparente, suave, flexible)."
    ]
}

# Lista para almacenar los mensajes del chat
mensajes = [
    {"type": "bot-message", "text": "Hola! En que puedo ayudarte? Escribe tu pregunta sobre reciclaje, sostenibilidad o manejo de residuos."}
]

# Ruta principal
@app.route("/", methods=["GET", "POST"])
def index():
    global mensajes
    if request.method == "POST":
        user_input = request.form["user_input"].lower()
        mensajes.append({"type": "user-message", "text": user_input})

        # Buscar respuesta
        palabras = set(user_input.split())  # Crear un conjunto con las palabras de la entrada
        respuesta = "Lo siento, no tengo información sobre eso. Puedes intentar con otra pregunta o ser más específico."

        # Buscar las combinaciones de palabras clave en el diccionario de respuestas
        for clave, respuestas_posibles in respuestas.items():
            clave_palabras = set(clave.split(" | "))
            # Verificar si todas las palabras clave están presentes en la entrada del usuario
            if clave_palabras.issubset(palabras):
                respuesta = random.choice(respuestas_posibles)
                break

        mensajes.append({"type": "bot-message", "text": respuesta})

    return render_template("index.html", messages=mensajes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)