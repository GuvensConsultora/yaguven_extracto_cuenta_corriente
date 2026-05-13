{
    'name': 'Listado de Movimientos de Clientes y Proveedores - Surtecnica',
    'version': '17.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Extracto de movimientos por partner y período con saldo corriente (estilo SISTRANS)',
    'description': """
Listado de Movimientos de Clientes y Proveedores
=================================================

Reporte PDF que replica el extracto SISTRANS: lista todos los movimientos contables
de un partner (cliente o proveedor) dentro de un período, mostrando saldo al inicio
y saldo corriente acumulado fila por fila.

Se accede desde:
    - Contabilidad → Clientes → Listado de Movimientos
    - Contabilidad → Proveedores → Listado de Movimientos

No modifica modelos nativos. Lee account.move.line como datasource de solo lectura.
    """,
    'author': 'Yagüven C.G.',
    'license': 'AGPL-3',
    'depends': [
        'account',
        'l10n_ar',
    ],
    'data': [
        'security/ir.model.access.csv',
        'wizard/listado_movimientos_wizard_views.xml',
        'report/listado_movimientos_report.xml',
        'report/listado_movimientos_template.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
