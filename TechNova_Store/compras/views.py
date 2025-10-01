from django.shortcuts import render, redirect

# Lista fixa de produtos (sem banco de dados)
PRODUTOS = [
    {
        'id': 1,
        'nome': '💻 Notebook Gamer',
        'descricao': 'Notebook para jogos de alta performance',
        'preco': 2500.00,
        'estoque': 10,
        'imagem': '💻'
    },
    {
        'id': 2,
        'nome': '🖱️ Mouse RGB',
        'descricao': 'Mouse gamer com iluminação RGB',
        'preco': 150.00,
        'estoque': 25,
        'imagem': '🖱️'
    },
    {
        'id': 3,
        'nome': '⌨️ Teclado Mecânico',
        'descricao': 'Teclado mecânico para gamers',
        'preco': 300.00,
        'estoque': 15,
        'imagem': '⌨️'
    },
    {
        'id': 4,
        'nome': '🎧 Headset Gamer',
        'descricao': 'Headset com áudio surround',
        'preco': 200.00,
        'estoque': 8,
        'imagem': '🎧'
    },
    {
        'id': 5,
        'nome': '🖥️ Monitor 24"',
        'descricao': 'Monitor Full HD 144Hz',
        'preco': 800.00,
        'estoque': 5,
        'imagem': '🖥️'
    }
]

def lista_produtos(request):
    carrinho = request.session.get('carrinho', {})
    
    # Calcular totais e preparar dados dos produtos
    total_carrinho = 0
    itens_carrinho = 0
    produtos_com_info = []
    
    for produto in PRODUTOS:
        produto_id_str = str(produto['id'])
        quantidade_carrinho = carrinho.get(produto_id_str, 0)
        estoque_disponivel = produto['estoque'] - quantidade_carrinho
        
        # Calcular total se estiver no carrinho
        if quantidade_carrinho > 0:
            total_carrinho += produto['preco'] * quantidade_carrinho
            itens_carrinho += quantidade_carrinho
        
        # Adicionar informações extras ao produto
        produto_com_info = produto.copy()
        produto_com_info['quantidade_carrinho'] = quantidade_carrinho
        produto_com_info['estoque_disponivel'] = estoque_disponivel
        produtos_com_info.append(produto_com_info)
    
    return render(request, 'compras/lista.html', {
        'produtos': produtos_com_info,
        'total_carrinho': total_carrinho,
        'itens_carrinho': itens_carrinho,
        'carrinho': carrinho
    })

def adicionar_carrinho(request, produto_id):
    if request.method == 'POST':
        quantidade = int(request.POST.get('quantidade', 1))
        
        # Inicializar carrinho na session
        if 'carrinho' not in request.session:
            request.session['carrinho'] = {}
        
        carrinho = request.session['carrinho']
        produto_id_str = str(produto_id)
        
        # Verificar se produto existe
        produto = next((p for p in PRODUTOS if p['id'] == produto_id), None)
        if not produto:
            return redirect('lista_produtos')
        
        # Verificar estoque
        quantidade_no_carrinho = carrinho.get(produto_id_str, 0)
        if (quantidade_no_carrinho + quantidade) <= produto['estoque']:
            carrinho[produto_id_str] = quantidade_no_carrinho + quantidade
            request.session['carrinho'] = carrinho
            request.session.modified = True
    
    return redirect('lista_produtos')

def finalizar_compra(request):
    if request.method == 'POST':
        # Limpar carrinho
        request.session['carrinho'] = {}
        request.session.modified = True
        return render(request, 'compras/sucesso.html')
    
    return redirect('lista_produtos')

def limpar_carrinho(request):
    if request.method == 'POST':
        request.session['carrinho'] = {}
        request.session.modified = True
    return redirect('lista_produtos')