## Controle para o Drone DLI E99
* Sistema para controlar o drone chinês e ter acesso a camera
* Criado a partir da Engenharia Reversa no applicativo [RC FPV](https://play.google.com/store/apps/details?id=com.cooingdv.rcfpv&hl=en_IN), o qual veio no manual porém não é compativel com o mesmo.
* Desenvolvido com o Python 3.14 por Markus Luan
* Na data deste commit (06/06/2026), faz apenas 2 dias que estou nessa investigação.

#### Descobertas
* O drone possuí uma porta UDP 7099 para comunicação rápida (não conecta, apenas troca dados)
* Possui uma porta RTSP 7070 que envia a imagem da camera através da rota [rtsp://192.168.1.1:7070/webcam](rtsp://192.168.1.1:7070/webcam)
* A camera só é ativada após o envio de um comando através do UDP
* O drone constantemente fica mandando uma mensagem  "02 02 00 00 00", porém nos primeiros testes estava enviando "48 02 00 00 00" (ainda não descobri porque mudou)

#### O que funciona
* Visualizar as imagens da camera inferior (Ainda não consegui habilitar a principal, nem mudar a resolução)
* Ligar e desligar as hélices (Ainda estou tentando entender como funciona o protocolo)

#### Referencias
* Repositório do Github: [marshallrichards/turbodrone](https://github.com/marshallrichards/turbodrone)
* Vídeo do Youtube: [E88 Drone Teardown | Inside a ₹1500 Drone](https://www.youtube.com/watch?v=rbG_0yUnsJ8)