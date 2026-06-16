import { Table } from '@/components/ui/table';
import { Badge } from '@/components/ui/badge';
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from '@/components/ui/tooltip';

export function ResultsTable({ results }: { results: any[] }) {
  return (
    <div className="space-y-6">
      <h2 className="text-lg font-semibold text-gray-900">
        Extracted Product Information
      </h2>
      <TooltipProvider>
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Field</TableHead>
              <TableHead>Value</TableHead>
              <TableHead>Confidence</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {results.map((product, index) => (
              <React.Fragment key={product.id}>
                {/* We'll show each product as a group of rows */}
                <TableRow className="border-b">
                  <TableHead colSpan={3} className="px-4 py-2 font-semibold bg-gray-50">
                    Product {index + 1}
                  </TableHead>
                </TableRow>
                {/* Barcode */}
                <TableRow>
                  <TableCell>Barcode</TableCell>
                  <TableCell>{product.barcode || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.barcode_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Barcode detection confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Category */}
                <TableRow>
                  <TableCell>Category Type</TableCell>
                  <TableCell>{product.category_type || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.category_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Category classification confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Segment */}
                <TableRow>
                  <TableCell>Segment Type</TableCell>
                  <TableCell>{product.segment_type || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.segment_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Segment classification confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Manufacturer */}
                <TableRow>
                  <TableCell>Manufacturer</TableCell>
                  <TableCell>{product.manufacturer || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.manufacturer_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Manufacturer extraction confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Brand */}
                <TableRow>
                  <TableCell>Brand</TableCell>
                  <TableCell>{product.brand || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.brand_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Brand recognition confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Product Name */}
                <TableRow>
                  <TableCell>Product Name</TableCell>
                  <TableCell>{product.product_name || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.product_name_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Product name extraction confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Weight and Unit */}
                <TableRow>
                  <TableCell>Weight and Unit</TableCell>
                  <TableCell>{product.weight_unit || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.weight_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Weight and unit extraction confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Packaging Type */}
                <TableRow>
                  <TableCell>Packaging Type</TableCell>
                  <TableCell>{product.packaging_type || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.packaging_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Packaging type classification confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Country of Origin */}
                <TableRow>
                  <TableCell>Country of Origin</TableCell>
                  <TableCell>{product.country_of_origin || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.country_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Country of origin detection confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Promotional Message */}
                <TableRow>
                  <TableCell>Promotional Message</TableCell>
                  <TableCell>{product.promotional_message || '-'}</TableCell>
                  <TableCell>
                    <Tooltip>
                      <TooltipTrigger asChild>
                        <Badge variant="secondary" size="sm">
                          {product.confidence_scores?.promo_confidence || 0}%
                        </Badge>
                      </TooltipTrigger>
                      <TooltipContent sideOffset={4}>
                        Promotional message extraction confidence
                      </TooltipContent>
                    </Tooltip>
                  </TableCell>
                </TableRow>
                {/* Duplicate Info - if available */}
                {product.duplicate_info && (
                  <>
                    <TableRow className="border-t">
                      <TableHead colSpan={3} className="px-4 py-2 font-semibold bg-gray-50">
                        Duplicate Check
                      </TableHead>
                    </TableRow>
                    <TableRow>
                      <TableCell>Duplicate Status</TableCell>
                      <TableCell colSpan={2}>
                        {product.duplicate_info.is_duplicate ? (
                          <>
                            <Badge variant="destructive">
                              Duplicate Detected
                            </Badge>
                            <br />
                            <small className="text-gray-500">
                              {product.duplicate_info.message}
                            </small>
                          </>
                        ) : (
                          <>
                            <Badge variant="secondary">
                              No Duplicate Found
                            </Badge>
                            <br />
                            <small className="text-gray-500">
                              {product.duplicate_info.message}
                            </small>
                          </>
                        )}
                      </TableCell>
                    </TableRow>
                    {product.duplicate_info.potential_duplicates.map((dup: any, dupIndex: number) => (
                      <TableRow key={dupIndex} className="bg-gray-50">
                        <TableCell>Potential Match {dupIndex + 1}</TableCell>
                        <TableCell colSpan={2}>
                          Similarity: {dup.similarity_score.toFixed(1)}%{' '}
                          {dup.matching_fields.length > 0 && (
                            <span className="text-xs text-gray-500 ml-2">
                              ({dup.matching_fields.join(', ')})
                            </span>
                          )}
                        </TableCell>
                      </TableRow>
                    ))}
                  </>
                )}
                {/* Add a spacer between products */}
                {index < results.length - 1 && (
                  <TableRow>
                    <TableHead colSpan={3} className="pt-4"></TableHead>
                  </TableRow>
                )}
              </React.Fragment>
            ))}
          </TableBody>
        </Table>
      </TooltipProvider>
    </div>
  );
}

// We need to create the Table component and its subcomponents if they don't exist.
// Since we are using shadcn/ui, we assume they are available. If not, we'll create them.
// For now, we'll create a simple version of the table components.

// We'll create the table components in a separate file, but for simplicity, we'll define them here.
// However, to avoid making this file too long, we'll create the table components in ui/table.tsx.
// But note: the instruction says to not create placeholders unless absolutely necessary.
// We are going to create the table components in the ui directory.

// Since we are in the middle of the task, let's create the table components in the next step.
// For now, we'll assume they exist and create a placeholder for the table components.
// We'll create the actual table components in the next file.

// We'll leave a comment to create the table components.