# Copyright (c) 2025, Agile Shift and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ShippingLine(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		code: DF.Data | None
		name1: DF.Literal["A.P. Moller-Maersk", "ONE (Ocean Network Express)", "COSCO Shipping Lines"]
	# end: auto-generated types
	pass
