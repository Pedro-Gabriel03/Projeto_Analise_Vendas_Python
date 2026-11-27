create table clientes (
	cliente_id INT primary key,
	nome varchar(100),
	email varchar(100),
	cidade varchar(100),
	estado char(2),
	data_cadastro date
);

create table produtos (
	produto_id INT primary key,
	produto varchar(100),
	categoria varchar(50),
	preco_unitario DECIMAL(10,2),
	custo_unitario DECIMAL(10,2)
);

create table pedidos (
	pedido_id INT primary key,
	cliente_id INT,
	data_pedido DATE,
	status VARCHAR(30),
	forma_pagamento varchar(50),
	
	foreign key (cliente_id)
	references clientes(cliente_id)
);

create table itens_pedido (
	item_id INT primary key,
	pedido_id INT,
	produto_id INT,
	quantidade INT,
	preco_unitario DECIMAL(10,2),
	desconto_percentual DECIMAL(4,2),
	
	foreign key (pedido_id)
	references pedidos(pedido_id),
		
	foreign key (produto_id)
	references produtos(produto_id)
);