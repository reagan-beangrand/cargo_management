# Copyright (c) 2025, Agile Shift and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class RouteDetail(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		airline: DF.Data | None
		carrier: DF.Literal["", "Amazon", "USPS", "UPS", "FedEx", "DHL", "LaserShip", "Drop Off", "Pick Up"]
		from_location: DF.Link | None
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		to_location: DF.Link | None
		transport: DF.Literal["Land", "Air", "Sea"]
		type: DF.Literal["Pickup", "Carriage", "Delivery"]
		vehicle: DF.Link | None
	# end: auto-generated types
	pass
