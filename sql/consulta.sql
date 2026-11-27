
SELECT
    clientes.nome AS cliente,
    pedidos.pedido_id AS pedido,
    pedidos.data_pedido,
    produtos.produto AS produto,
    itens_pedido.quantidade,
    itens_pedido.preco_unitario,
    itens_pedido.quantidade * itens_pedido.preco_unitario AS total_item

FROM pedidos

INNER JOIN clientes
    ON pedidos.cliente_id = clientes.cliente_id

INNER JOIN itens_pedido
    ON pedidos.pedido_id = itens_pedido.pedido_id

INNER JOIN produtos
    ON itens_pedido.produto_id = produtos.produto_id

ORDER BY pedidos.data_pedido;
