from odoo import models


class ListadoMovimientosReport(models.AbstractModel):
    _name = 'report.surtecnica_listado_movimientos.report_listado_movimientos'
    _description = 'Listado de Movimientos - Datos del reporte'

    def _get_report_values(self, docids, data=None):
        wizards = self.env['surtecnica.listado.movimientos.wizard'].browse(docids)
        report_data = {wizard.id: self._build_data(wizard) for wizard in wizards}
        return {
            'doc_ids': docids,
            'doc_model': 'surtecnica.listado.movimientos.wizard',
            'docs': wizards,
            'data': data,
            'report_data': report_data,
        }

    def _build_data(self, wizard):
        account_type = 'asset_receivable' if wizard.tipo == 'cliente' else 'liability_payable'
        sign = 1 if wizard.tipo == 'cliente' else -1

        base_domain = [
            ('partner_id', '=', wizard.partner_id.id),
            ('company_id', '=', wizard.company_id.id),
            ('parent_state', '=', 'posted'),
            ('account_id.account_type', '=', account_type),
        ]

        initial_lines = self.env['account.move.line'].search_read(
            base_domain + [('date', '<', wizard.date_from)],
            ['balance'],
        )
        saldo_inicial = sign * sum(line['balance'] for line in initial_lines)

        move_lines = self.env['account.move.line'].search(
            base_domain + [
                ('date', '>=', wizard.date_from),
                ('date', '<=', wizard.date_to),
            ],
            order='date asc, id asc',
        )

        rows = []
        running = saldo_inicial
        total_debe = 0.0
        total_haber = 0.0
        for line in move_lines:
            running += sign * line.balance
            rows.append({
                'date': line.date,
                'movimiento': self._format_movimiento(line, wizard.tipo),
                'comprobante': self._format_comprobante(line),
                'debe': line.debit,
                'haber': line.credit,
                'saldo': running,
            })
            total_debe += line.debit
            total_haber += line.credit

        return {
            'saldo_inicial': saldo_inicial,
            'rows': rows,
            'total_debe': total_debe,
            'total_haber': total_haber,
            'saldo_final': running,
            'currency': wizard.company_id.currency_id,
        }

    def _format_movimiento(self, line, tipo):
        move = line.move_id
        if move.l10n_latam_document_type_id:
            return move.l10n_latam_document_type_id.name or ''
        if move.payment_id:
            return 'Cobro' if tipo == 'cliente' else 'Pago'
        return 'Ajuste'

    def _format_comprobante(self, line):
        return line.move_id.name or ''
