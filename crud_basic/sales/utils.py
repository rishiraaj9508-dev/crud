import matplotlib
matplotlib.use('Agg')  # Non-interactive backend to run headlessly in Django
import matplotlib.pyplot as plt
import io
import base64

# Premium Color Palette
COLORS = ['#4e73df', '#1cc88a', '#36b9cc', '#f6c23e', '#e74a3b', '#858796', '#5a5c69']

def get_base64_graph(fig):
    """
    Helper to convert matplotlib figure to base64 string
    """
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png', bbox_inches='tight', dpi=150)
    buffer.seek(0)
    image_png = buffer.getvalue()
    graph = base64.b64encode(image_png).decode('utf-8')
    buffer.close()
    plt.close(fig)
    return graph

def generate_sales_by_product_chart(sales_queryset):
    """
    Generates a bar chart showing Total Revenue by Product.
    """
    product_totals = {}
    for sale in sales_queryset:
        name = sale.product_name
        product_totals[name] = product_totals.get(name, 0) + float(sale.total_revenue)
        
    if not product_totals:
        return None

    products = list(product_totals.keys())
    revenues = list(product_totals.values())

    fig, ax = plt.subplots(figsize=(6, 4))
    
    # Sort data for better visual appeal
    sorted_pairs = sorted(zip(revenues, products))
    sorted_revenues, sorted_products = zip(*sorted_pairs)
    
    bars = ax.barh(sorted_products, sorted_revenues, color=COLORS[:len(products)])
    
    # Style chart
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#cccccc')
    ax.spines['bottom'].set_color('#cccccc')
    ax.tick_params(colors='#555555')
    ax.set_title("Revenue by Product ($)", fontsize=14, pad=15, fontweight='bold', color='#333333')
    ax.xaxis.grid(True, linestyle='--', alpha=0.6, color='#e5e5e5')
    ax.set_axisbelow(True)

    # Add value labels to the bars
    for bar in bars:
        width = bar.get_width()
        ax.text(width + (max(sorted_revenues) * 0.01), bar.get_y() + bar.get_height()/2, 
                f"${width:,.2f}", 
                ha='left', va='center', fontsize=9, color='#555555', fontweight='semibold')

    return get_base64_graph(fig)

def generate_category_share_chart(sales_queryset):
    """
    Generates a pie chart showing Sales share by Category.
    """
    category_totals = {}
    for sale in sales_queryset:
        cat = sale.category
        category_totals[cat] = category_totals.get(cat, 0) + float(sale.total_revenue)

    if not category_totals:
        return None

    categories = list(category_totals.keys())
    revenues = list(category_totals.values())

    fig, ax = plt.subplots(figsize=(5, 4))
    
    # Plot donut chart for premium aesthetic
    wedges, texts, autotexts = ax.pie(
        revenues, 
        labels=categories, 
        autopct='%1.1f%%', 
        startangle=140, 
        colors=COLORS[:len(categories)],
        wedgeprops=dict(width=0.4, edgecolor='w', linewidth=2),
        textprops=dict(color='#333333')
    )
    
    # Customize percentage text size and weight
    for autotext in autotexts:
        autotext.set_fontsize(9)
        autotext.set_fontweight('bold')
        autotext.set_color('white')

    ax.set_title("Sales Share by Category", fontsize=14, pad=15, fontweight='bold', color='#333333')
    
    return get_base64_graph(fig)
