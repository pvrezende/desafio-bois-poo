# 🐂 Desafio dos Bois - Festival de Parintins 2026

Este projeto foi desenvolvido com o objetivo de aplicar, na prática, os principais conceitos de Programação Orientada a Objetos (POO), através de uma simulação do tradicional Festival de Parintins, onde os bois Caprichoso (azul) e Garantido (vermelho) disputam o título de campeão.

A proposta consiste em criar um sistema em Python capaz de representar os bois, os jurados e o processo de avaliação, utilizando conceitos como encapsulamento, herança, polimorfismo e organização modular do código.

O sistema simula uma competição onde jurados atribuem notas aos bois, e ao final é calculada a pontuação total de cada um para determinar o vencedor da disputa.

A estrutura do projeto está organizada da seguinte forma:

desafio-bois-poo  
│  
├── models/  
│   ├── Boi.py  
│   ├── BoiEspecial.py  
│   ├── Jurado.py  
│   ├── ArvoreDeJurados.py  
│   ├── Competicao.py  
│  
├── main.py  
└── README.md  

O projeto utiliza o conceito de encapsulamento na classe Boi, onde os atributos nome, cor e pontuação são privados e acessados por meio de métodos getters e setters. Isso garante maior controle sobre os dados e segue boas práticas de programação orientada a objetos.

A herança é aplicada na classe BoiEspecial, que herda características da classe Boi e adiciona um novo atributo chamado categoria especial. Além disso, o método mostrar_info é sobrescrito (polimorfismo), permitindo exibir informações adicionais específicas dessa classe.

A classe Jurado representa os avaliadores da competição, sendo responsável por armazenar as notas atribuídas a cada boi e fornecer essas informações para o sistema através do método avaliar.

O projeto também conta com uma implementação opcional de uma árvore binária de jurados, permitindo armazenar os jurados de forma organizada e percorrê-los em ordem alfabética. Essa estrutura reforça o uso de conceitos mais avançados, como estruturas de dados combinadas com orientação a objetos.

A classe Competicao é responsável por coordenar todo o sistema, recebendo os bois e a lista de jurados, somando as pontuações atribuídas e determinando o campeão final com base no total de pontos.

Durante a execução do programa, os bois são criados com suas respectivas características, os jurados são definidos com suas notas, e a competição é realizada. Ao final, o sistema exibe as informações completas dos bois e anuncia o vencedor ou um possível empate.

Para executar o projeto, basta acessar a pasta raiz no terminal e utilizar o seguinte comando:

python main.py

Ao rodar o sistema, será exibido o resultado final da competição, incluindo as pontuações de cada boi e a declaração do campeão do Festival de Parintins.

Este projeto demonstra na prática conceitos fundamentais de Programação Orientada a Objetos, como encapsulamento, herança, polimorfismo e organização modular, além de apresentar uma aplicação temática inspirada na cultura brasileira.

Desenvolvido por Paulo Rezende, com foco em desenvolvimento Full Stack e Mobile, buscando sempre aplicar conceitos teóricos em soluções práticas e funcionais.

Este projeto possui caráter educacional e tem como objetivo consolidar o aprendizado em Programação Orientada a Objetos, preparando o desenvolvedor para desafios mais avançados no desenvolvimento de software.